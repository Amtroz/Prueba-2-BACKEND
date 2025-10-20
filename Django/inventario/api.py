import requests
from django.conf import settings
def api_headers():
    return {
        "Content-Type": "application/json",
        "Clave-De-Autenticacion": settings.API_KEY
    }
def api_base():
    return settings.API_BASE.rstrip('/')
def list_items(entidad):
    url = f"{api_base()}/{entidad}"
    r = requests.get(url, headers=api_headers(), timeout=10)
    r.raise_for_status()
    return r.json()
def get_item(entidad, item_id):
    url = f"{api_base()}/{entidad}/{item_id}"
    r = requests.get(url, headers=api_headers(), timeout=10)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return r.json()
def create_item(entidad, data):
    url = f"{api_base()}/{entidad}"
    r = requests.post(url, headers=api_headers(), json=data, timeout=10)
    r.raise_for_status()
    return r.json()
def update_item(entidad, item_id, data):
    url = f"{api_base()}/{entidad}/{item_id}"
    r = requests.put(url, headers=api_headers(), json=data, timeout=10)
    r.raise_for_status()
    return r.json()
def delete_item(entidad, item_id):
    url = f"{api_base()}/{entidad}/{item_id}"
    r = requests.delete(url, headers=api_headers(), timeout=10)
    r.raise_for_status()
    return True