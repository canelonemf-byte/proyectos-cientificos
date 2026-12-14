import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "app"))


def test_registrado_y_programado(monkeypatch, tmp_path):
    import agents.matriz_el_prat_agents as mx
    monkeypatch.setattr(mx, "actualizar_todo", lambda: {"estado": "ok"})
    monkeypatch.setattr(mx, "WEEKLY_STATUS", tmp_path / "w.json")  # nunca escribir en data/ real
    st = {}
    assert mx.run_weekly_due(st, now=1e9) and not mx.run_weekly_due(st, now=1e9 + 3600)
    assert mx.MatrizActualizarTodo.name == "matriz_actualizar_todo"
    assert json.loads((tmp_path / "w.json").read_text())["ts"] == 1e9


def test_semanal_persiste_tras_reinicio(monkeypatch, tmp_path):
    """A4: con el estado en memoria vacío (reinicio) se respeta la última ejecución guardada en disco."""
    import agents.matriz_el_prat_agents as mx
    llamadas = []
    monkeypatch.setattr(mx, "actualizar_todo", lambda: llamadas.append(1) or {"estado": "ok"})
    monkeypatch.setattr(mx, "WEEKLY_STATUS", tmp_path / "w.json")
    assert mx.run_weekly_due({}, now=1e9)
    assert not mx.run_weekly_due({}, now=1e9 + 86400)          # "reinicio" al día siguiente: no repite
    assert mx.run_weekly_due({}, now=1e9 + mx.WEEKLY + 1)      # pasada la semana: sí
    assert len(llamadas) == 2


def test_semanal_estado_corrupto_no_rompe(monkeypatch, tmp_path):
    import agents.matriz_el_prat_agents as mx
    monkeypatch.setattr(mx, "actualizar_todo", lambda: {"estado": "ok"})
    w = tmp_path / "w.json"; w.write_text("no es json")
    monkeypatch.setattr(mx, "WEEKLY_STATUS", w)
    assert mx.run_weekly_due({}, now=1e9)
