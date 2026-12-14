import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()  # .env del cwd, si existe; no pisa variables ya definidas
_LITELLM_ENV = Path(os.getenv("LITELLM_ENV_FILE", Path.home() / ".secrets" / "litellm.env"))
if _LITELLM_ENV.is_file():
    load_dotenv(_LITELLM_ENV, override=False)  # clientes leen la clave del archivo, nunca del código

class Settings:
    LITELLM_BASE_URL = os.getenv("LITELLM_BASE_URL", "http://localhost:4000")
    LITELLM_API_KEY = os.getenv("LITELLM_MASTER_KEY", "")
    AGS_API_KEY = os.getenv("AGS_API_KEY", "")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    AGS_BASE_URL = os.getenv("AGS_BASE_URL", "http://localhost:8000")
    HEALTH_TIMEOUT = float(os.getenv("HEALTH_TIMEOUT", "2"))
    INTEGRATIONS = {
        "llp_api_gateway": os.getenv("LLP_API_GATEWAY_URL", ""),
        "omniscience": os.getenv("OMNISCIENCE_URL", ""),
        "quantum_blueprint": os.getenv("QUANTUM_BLUEPRINT_URL", ""),
        "ordenador_hibrido": os.getenv("ORDENADOR_HIBRIDO_URL", ""),
        "simulador_cuantico": os.getenv("SIMULADOR_CUANTICO_URL", ""),
        "remplast_q": os.getenv("REMPLAST_Q_URL", ""),
        "cero_a": os.getenv("CERO_A_URL", ""),
    }

settings = Settings()
