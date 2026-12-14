"""Bucle continuo del supervisor.

    python -m app.autopilot                 # sin fin (Ctrl+C o archivo STOP para parar)
    python -m app.autopilot --cycles 3      # prueba

Cada ciclo: reencola tareas atascadas, siembra las revisiones estándar que tocan (cada
--reseed segundos por proyecto y tipo), ejecuta las pendientes y escribe reports/.
Deja un latido en la cola para que GET /supervisor/status sepa si está vivo.
"""
import argparse
import importlib
import logging
import os
import signal
import sys
import time
from pathlib import Path

APP = Path(__file__).resolve().parent
if str(APP) not in sys.path:
    sys.path.insert(0, str(APP))

from supervisor import Supervisor  # noqa: E402

# Módulos que se recargan en cada ciclo (orden de dependencias) para no usar nunca
# projects.json ni código de comprobaciones obsoletos.
RELOAD_ORDER = ["projects.manifest", "projects.knowledge", "projects",
                "supervisor.checks", "supervisor.supervisor", "supervisor"]


def reload_config():
    """Vacía la caché del manifiesto y recarga el código de comprobaciones.
    Devuelve la clase Supervisor recién cargada."""
    for name in RELOAD_ORDER:
        mod = sys.modules.get(name)
        if mod is not None:
            importlib.reload(mod)
    import supervisor as _s
    return _s.Supervisor


def acquire_lock(pid_file):
    """Bloqueo exclusivo sobre pid_file y escribe el PID real de Python.
    Devuelve el descriptor abierto, o None si ya hay otra instancia activa."""
    Path(pid_file).parent.mkdir(parents=True, exist_ok=True)
    pid_path = Path(pid_file)
    pid_fd = os.open(str(pid_path), os.O_RDWR | os.O_CREAT, 0o644)
    try:
        if os.name == "nt":
            import msvcrt
            lock_fd = os.open(str(pid_path) + ".lock", os.O_RDWR | os.O_CREAT, 0o644)
            if os.fstat(lock_fd).st_size == 0:
                os.write(lock_fd, b"\0")
            os.lseek(lock_fd, 0, os.SEEK_SET)
            try:
                msvcrt.locking(lock_fd, msvcrt.LK_NBLCK, 1)
            except OSError:
                os.close(lock_fd)
                os.close(pid_fd)
                return None
            os.ftruncate(pid_fd, 0)
            os.lseek(pid_fd, 0, os.SEEK_SET)
            os.write(pid_fd, f"{os.getpid()}\n".encode())
            os.fsync(pid_fd)
            os.close(pid_fd)
            return lock_fd
        else:
            import fcntl
            fcntl.flock(pid_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        os.close(pid_fd)
        return None
    os.ftruncate(pid_fd, 0)
    os.lseek(pid_fd, 0, os.SEEK_SET)
    os.write(pid_fd, f"{os.getpid()}\n".encode())
    os.fsync(pid_fd)
    return pid_fd

log = logging.getLogger("autopilot")

# Informes por app: antes se lanzaban en CADA ciclo (60 s) con timeout de 120 s y el 9-11-2026
# un ciclo superó ese límite. Ahora se espacian (por defecto 20 min) y se registra la duración.
APP_REPORTS_INTERVAL = float(os.getenv("AGS_APP_REPORTS_INTERVAL", 20 * 60))
APP_REPORTS_TIMEOUT = float(os.getenv("AGS_APP_REPORTS_TIMEOUT", 300))
APP_REPORTS_SCRIPT = APP.parent / "scripts" / "build_app_reports.py"


def maybe_build_app_reports(state: dict, now: float | None = None, runner=None) -> dict | None:
    """Ejecuta scripts/build_app_reports.py --apps-only si han pasado APP_REPORTS_INTERVAL
    segundos desde la última vez (estado en state["build_app_reports"]). Devuelve un resumen
    {"rc", "segundos", "timeout"} o None si aún no tocaba. runner permite inyectar subprocess.run en tests."""
    import subprocess
    now = time.time() if now is None else now
    if now - state.get("build_app_reports", 0) < APP_REPORTS_INTERVAL:
        return None
    state["build_app_reports"] = now
    if not APP_REPORTS_SCRIPT.is_file():
        return None
    runner = runner or subprocess.run
    t0 = time.monotonic()
    try:
        r = runner([sys.executable, str(APP_REPORTS_SCRIPT), "--apps-only"], cwd=str(APP.parent),
                   timeout=APP_REPORTS_TIMEOUT, check=False, capture_output=True)
        res = {"rc": getattr(r, "returncode", None), "segundos": round(time.monotonic() - t0, 1), "timeout": False}
    except subprocess.TimeoutExpired:
        res = {"rc": None, "segundos": round(time.monotonic() - t0, 1), "timeout": True}
    lvl = logging.INFO if res["rc"] == 0 else logging.WARNING
    log.log(lvl, "build_app_reports: rc=%s duracion=%.1fs timeout=%s (limite %.0fs, cada %.0fs)",
            res["rc"], res["segundos"], res["timeout"], APP_REPORTS_TIMEOUT, APP_REPORTS_INTERVAL)
    return res

# A1 (revisión 2-12-2026): si monitor_servicios da "aviso" con servicios caídos en 2 comprobaciones
# seguidas, se lanza scripts/recuperar_todo.sh --solo-servicios en segundo plano (idempotente: solo
# arranca lo que no responde). Con espera mínima entre intentos para no entrar en bucle.
# Desactivar con AGS_AUTORECOVER=0.
AUTORECOVER = os.getenv("AGS_AUTORECOVER", "1") != "0"
AUTORECOVER_AVISOS = int(os.getenv("AGS_AUTORECOVER_AVISOS", 2))
AUTORECOVER_COOLDOWN = float(os.getenv("AGS_AUTORECOVER_COOLDOWN", 30 * 60))
RECOVER_SCRIPT = APP.parent / "scripts" / "recuperar_todo.sh"
RECOVER_LOG = Path(os.getenv("AGS_AUTORECOVER_LOG", "/workspace/agsgpt/recuperar_auto.log"))
MONITOR_STATUS = APP.parent / "data" / "subagentes" / "monitor_servicios.json"


def maybe_autorecover(state: dict, now: float | None = None, status_file: Path | None = None,
                      launcher=None) -> str | None:
    """Llamar justo después de que monitor_servicios se haya ejecutado. Lleva la cuenta de avisos
    seguidos en state["monitor_avisos"]; al llegar a AUTORECOVER_AVISOS lanza el script de recuperación.
    Devuelve "lanzado", "cooldown", "aviso_1"... o None si todo responde. launcher permite inyectar en tests."""
    if not AUTORECOVER:
        return None
    import json
    now = time.time() if now is None else now
    status_file = status_file or MONITOR_STATUS
    try:
        st = json.loads(Path(status_file).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    caidos = [k for k, v in (st.get("servicios") or {}).items() if v != "http_200"]
    if st.get("estado") == "ok" or not caidos:
        state["monitor_avisos"] = 0
        return None
    state["monitor_avisos"] = state.get("monitor_avisos", 0) + 1
    if state["monitor_avisos"] < AUTORECOVER_AVISOS:
        log.warning("monitor_servicios: aviso %d/%d, no responden %s", state["monitor_avisos"], AUTORECOVER_AVISOS, caidos)
        return f"aviso_{state['monitor_avisos']}"
    if now - state.get("autorecover_last", 0) < AUTORECOVER_COOLDOWN:
        log.warning("monitor_servicios: %s siguen caídos; recuperación en espera (cooldown)", caidos)
        return "cooldown"
    state["autorecover_last"] = now
    state["monitor_avisos"] = 0
    if launcher is None:
        import subprocess
        def launcher(cmd):
            RECOVER_LOG.parent.mkdir(parents=True, exist_ok=True)
            with open(RECOVER_LOG, "ab") as fh:
                subprocess.Popen(cmd, cwd=str(APP.parent), stdout=fh, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, start_new_session=True)
    if not RECOVER_SCRIPT.is_file():
        log.error("monitor_servicios: falta %s; no puedo recuperar %s", RECOVER_SCRIPT, caidos)
        return None
    launcher(["bash", str(RECOVER_SCRIPT), "--solo-servicios"])
    log.warning("monitor_servicios: %d avisos seguidos (%s): lanzado recuperar_todo.sh --solo-servicios (log %s)",
                AUTORECOVER_AVISOS, caidos, RECOVER_LOG)
    return "lanzado"


_stop = False


def _handle(sig, _frm):
    global _stop
    _stop = True
    log.info("señal %s recibida: paro al terminar el ciclo", sig)


def main(argv=None):
    ap = argparse.ArgumentParser(description="AGs-Core v3.6 autopilot")
    ap.add_argument("--cycles", type=int, default=0, help="0 = sin fin")
    ap.add_argument("--interval", type=float, default=float(os.getenv("AGS_AUTOPILOT_INTERVAL", 60)))
    ap.add_argument("--reseed", type=float, default=float(os.getenv("AGS_AUTOPILOT_RESEED", 6 * 3600)),
                    help="segundos entre revisiones del mismo proyecto y tipo")
    ap.add_argument("--max-workers", type=int, default=None)
    ap.add_argument("--workers-per-project", type=int, default=None)
    ap.add_argument("--stop-file", default=os.getenv("AGS_AUTOPILOT_STOP", str(APP.parent / "data" / "STOP")))
    ap.add_argument("--pid-file", default=os.getenv("AGS_AUTOPILOT_PIDFILE", str(APP.parent / "data" / "autopilot.pid")))
    ap.add_argument("--no-reload", action="store_true", help="no recargar config/código cada ciclo")
    a = ap.parse_args(argv)
    logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    signal.signal(signal.SIGTERM, _handle)
    signal.signal(signal.SIGINT, _handle)
    lock_fd = acquire_lock(a.pid_file)
    if lock_fd is None:
        log.error("ya hay otro autopilot activo (bloqueo %s): salgo", a.pid_file)
        return 2
    sup = Supervisor(max_workers=a.max_workers, workers_per_project=a.workers_per_project)
    log.info("autopilot iniciado: %d proyectos, max_workers=%d, sub-agentes/proyecto=%d, intervalo=%ss, reseed=%ss",
             len(sup.projects()), sup.max_workers, sup.workers_per_project, a.interval, a.reseed)
    import agents  # noqa: F401  registra los agentes (incluye sub-agentes)
    _sub_state = {}
    n = 0
    while not _stop and (a.cycles == 0 or n < a.cycles):
        if Path(a.stop_file).exists():
            log.info("archivo STOP encontrado (%s): paro", a.stop_file)
            break
        n += 1
        try:
            if not a.no_reload:
                Sup = reload_config()
                sup = Sup(max_workers=a.max_workers, workers_per_project=a.workers_per_project)
            stale = sup.queue.requeue_stale()
            seeded = sup.seed(a.reseed)
            try:  # sub-agentes locales (CPU, intervalos propios, estado en data/subagentes/)
                import agents.subagents as _sa
                ran = _sa.run_due(_sub_state)
                if ran:
                    log.info("sub-agentes ejecutados: %s", ",".join(ran))
                if "monitor_servicios" in ran:
                    maybe_autorecover(_sub_state)
            except Exception:
                log.exception("fallo en sub-agentes")
            try:  # matriz_el_prat: ingesta diaria de fuentes públicas (no bloquea si una fuente cae)
                import agents.matriz_el_prat_agents as _mx
                if _mx.run_due(_sub_state):
                    log.info("matriz_el_prat: ciclo de ingesta completado")
                if _mx.run_weekly_due(_sub_state):
                    log.info("matriz_el_prat: actualizar_todo semanal completado")
            except Exception:
                log.exception("fallo en matriz_el_prat")
            stats = sup.run_cycle(max_tasks=10_000)
            try:  # informes por app (DB+xlsx propios; no mezcla): cada 15-30 min, no en cada ciclo
                maybe_build_app_reports(_sub_state)
            except Exception:
                log.exception("fallo en build_app_reports")
            sup.queue.kv_set("autopilot_heartbeat", {"ts": time.time(), "pid": os.getpid(), "cycle": n, "interval": a.interval})
            lvl = logging.WARNING if stats["errors"] else logging.INFO
            log.log(lvl, "ciclo %d: sembradas=%d reencoladas=%d hechas=%d errores=%d (%.1fs) cola=%s",
                    n, seeded, stale, stats["done"], stats["errors"], stats["seconds"], sup.queue.counts())
            for e in sup.queue.events(5, "error"):
                if e["ts"] >= stats["ts"] - stats["seconds"] - 1:
                    log.error("tarea %s: %s", e["task_id"], e["message"][:300])
        except Exception:
            log.exception("fallo en el ciclo %d", n)
        if a.cycles and n >= a.cycles:
            break
        t_end = time.time() + a.interval
        while not _stop and time.time() < t_end:
            time.sleep(min(1.0, a.interval))
    hb = sup.queue.kv_get("autopilot_heartbeat") or {}
    hb.update({"ts": time.time(), "stopped": True, "pid": os.getpid()})
    sup.queue.kv_set("autopilot_heartbeat", hb)
    log.info("autopilot detenido tras %d ciclos", n)
    os.close(lock_fd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
