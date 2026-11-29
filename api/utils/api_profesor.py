import requests
from api.settings import API_BASE_URL, CABECERAS_API

def verificar_recurso_existe(tipo_recurso: str, recurso_id: int) -> bool:
    try:
        url = f"{API_BASE_URL}/{tipo_recurso}/{recurso_id}"
        respuesta = requests.get(url, headers=CABECERAS_API, timeout=5)
        return respuesta.status_code == 200
    except Exception:
        return False