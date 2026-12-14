"""UCS unificado: /memories, /prune, BM25, cabecera X-API-Key y doc_chunker v1.2.
Autoría: Lázaro López Paz, El Prat de Llobregat, Barcelona, España, con asistencia de IA. Licencia: MIT."""
import importlib, os, sys
from datetime import datetime, timedelta, timezone
import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "ucs"))
KEY = {"X-API-Key": "test-key"}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("UCS_MEMORY_DB", str(tmp_path / "ucs.db"))
    import memory_store
    importlib.reload(memory_store)
    import main
    monkeypatch.setattr(main, "memory_store", memory_store)
    return TestClient(main.app), memory_store


def _note(s, f, imp=0.5):
    return {"action": "ADD", "memory_note": {"subject": s, "fact_contents": f, "keywords": [], "importance_score": imp}}


def test_memories_and_prune_require_key(client):
    c, _ = client
    assert c.get("/memories").status_code == 401
    assert c.post("/prune").status_code == 401
    assert c.get("/memories", headers={"X-API-Key": "mala"}).status_code == 401
    assert c.get("/memories", headers=KEY).status_code == 200
    assert c.post("/prune", headers=KEY).status_code == 200


def test_memories_no_null_and_prune_deletes_forgotten(client):
    c, store = client
    a = c.post("/ingest", json=_note("Viejo", "dato antiguo"), headers=KEY).json()["id"]
    b = c.post("/ingest", json=_note("Fijado", "dato critico", 0.98), headers=KEY).json()["id"]
    old = (datetime.now(timezone.utc) - timedelta(days=365)).isoformat()
    with store._conn() as con:
        con.execute("UPDATE memories SET last_access=? WHERE id=?", (old, a))
    mems = c.get("/memories", headers=KEY).json()
    assert {m["id"] for m in mems} == {a, b}
    assert all(v is not None for m in mems for v in m.values())
    assert next(m for m in mems if m["id"] == b)["days_left"] == ""
    r = c.post("/prune", headers=KEY).json()
    assert r["deleted_count"] == 1
    assert [m["id"] for m in c.get("/memories", headers=KEY).json()] == [b]


def test_chat_bm25_accents_plurals(client):
    c, _ = client
    a = c.post("/ingest", json=_note("Remplast-Q", "Eliminación de microplásticos en lodos de depuradora"), headers=KEY).json()["id"]
    c.post("/ingest", json=_note("CERO-A", "Amoníaco verde con hidrógeno"), headers=KEY)
    r = c.post("/chat", json={"message": "microplastico en el lodo", "top_k": 1}, headers=KEY).json()
    assert r["used_memory_ids"] == [a]


def test_doc_chunker_v12_sends_optional_key(monkeypatch, tmp_path):
    import doc_chunker
    importlib.reload(doc_chunker)
    assert doc_chunker.CHUNKER_VERSION == "1.2"
    sent = []

    class FakeResp:
        status_code = 201
        def raise_for_status(self): pass

    def fake_post(self, url, json=None, timeout=None, **kw):
        sent.append(dict(self.headers))
        return FakeResp()

    monkeypatch.setattr(doc_chunker, "MANIFEST", tmp_path / "m.json")
    monkeypatch.setattr("requests.Session.post", fake_post)
    monkeypatch.setenv("AGS_API_KEY", "k-prueba")
    monkeypatch.delenv("UCS_API_KEY", raising=False)
    f = tmp_path / "d.md"
    f.write_text("# T\n\nPárrafo uno sobre energía.\n", encoding="utf-8")
    assert doc_chunker.ingest_document(str(f), "Prueba", 0.6) == 0
    assert sent and sent[0].get("X-API-Key") == "k-prueba"
    assert "para" not in doc_chunker._keywords_for("para", "como esta energia")


def test_ui_has_status_tab_and_key_header():
    src = open(os.path.join(os.path.dirname(__file__), "..", "ucs", "ui_streamlit.py"), encoding="utf-8").read()
    assert "Estado de Memoria" in src and '"/memories"' in src and '"/prune"' in src
    assert "X-API-Key" in src and "track_streamlit_visit" in src
