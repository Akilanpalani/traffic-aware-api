import time
from typing import Dict

_store: Dict[str, dict] = {}

def save_item(item_id: str, payload: dict) -> None:
    _store[item_id] = payload

def get_item(item_id: str) -> dict:
    return _store.get(item_id, {})

def store_size() -> int:
    return len(_store)