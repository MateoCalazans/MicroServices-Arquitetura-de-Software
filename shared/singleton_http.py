import requests
from typing import Any

class Singleton(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]

class HttpClient(metaclass=Singleton):
    """Cliente HTTP singleton – reutiliza uma única instância."""
    def post(self, url: str, json: dict, **kw) -> Any:
        return requests.post(url, json=json, timeout=5, **kw)