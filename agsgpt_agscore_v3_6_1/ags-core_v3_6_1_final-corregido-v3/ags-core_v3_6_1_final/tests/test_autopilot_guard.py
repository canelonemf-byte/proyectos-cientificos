import json, sys
from pathlib import Path
APP = Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))
import autopilot  # noqa: E402


def test_single_instance_lock(tmp_path):
    pf = tmp_path / "ap.pid"
    fd = autopilot.acquire_lock(pf)
    assert fd is not None
    import os
    assert pf.read_text().strip() == str(os.getpid())
    assert autopilot.acquire_lock(pf) is None
    os.close(fd)
    fd2 = autopilot.acquire_lock(pf)
    assert fd2 is not None
    os.close(fd2)


def test_main_refuses_second_instance(tmp_path):
    pf = tmp_path / "ap.pid"
    fd = autopilot.acquire_lock(pf)
    try:
        assert autopilot.main(["--cycles", "1", "--pid-file", str(pf), "--stop-file", str(tmp_path / "S")]) == 2
    finally:
        import os; os.close(fd)


def test_reload_picks_up_new_manifest(tmp_path, monkeypatch):
    m = tmp_path / "projects.json"
    m.write_text(json.dumps({"version": "1", "projects": [{"id": "a"}]}))
    monkeypatch.setenv("AGS_PROJECTS_MANIFEST", str(m))
    autopilot.reload_config()
    import projects.manifest as M
    assert M.project_ids() == ["a"]
    m.write_text(json.dumps({"version": "2", "projects": [{"id": "a"}, {"id": "b"}]}))
    assert M.project_ids() == ["a"]  # caché lru
    autopilot.reload_config()
    import projects.manifest as M2
    assert M2.project_ids() == ["a", "b"]
    monkeypatch.delenv("AGS_PROJECTS_MANIFEST")
    autopilot.reload_config()


def _mon(tmp_path, estado, servicios):
    f = tmp_path / "monitor_servicios.json"
    f.write_text(json.dumps({"estado": estado, "servicios": servicios}))
    return f


def test_autorecover_tras_dos_avisos(tmp_path):
    """A1: 2 avisos seguidos de monitor_servicios lanzan recuperar_todo.sh --solo-servicios (una vez, con cooldown)."""
    lanzados = []
    st = {}
    caido = _mon(tmp_path, "aviso", {"api_8000": "http_200", "matriz_8510": "caido"})
    assert autopilot.maybe_autorecover(st, now=1e9 + 1000, status_file=caido, launcher=lanzados.append) == "aviso_1"
    assert not lanzados
    assert autopilot.maybe_autorecover(st, now=1e9 + 1300, status_file=caido, launcher=lanzados.append) == "lanzado"
    assert lanzados and lanzados[0][-1] == "--solo-servicios" and lanzados[0][1].endswith("recuperar_todo.sh")
    autopilot.maybe_autorecover(st, now=1e9 + 1600, status_file=caido, launcher=lanzados.append)
    assert autopilot.maybe_autorecover(st, now=1e9 + 1900, status_file=caido, launcher=lanzados.append) == "cooldown"
    assert len(lanzados) == 1


def test_autorecover_reinicia_cuenta_si_todo_ok(tmp_path):
    lanzados = []
    st = {}
    caido = _mon(tmp_path, "aviso", {"hybrix_8520": "caido"})
    autopilot.maybe_autorecover(st, now=1, status_file=caido, launcher=lanzados.append)
    ok = tmp_path / "ok.json"; ok.write_text(json.dumps({"estado": "ok", "servicios": {"hybrix_8520": "http_200"}}))
    assert autopilot.maybe_autorecover(st, now=2, status_file=ok, launcher=lanzados.append) is None
    assert autopilot.maybe_autorecover(st, now=3, status_file=caido, launcher=lanzados.append) == "aviso_1"
    assert not lanzados
