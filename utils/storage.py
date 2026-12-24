"""
Persistence helpers for saving user watchlist, reading list, and custom reviews locally.
"""
import json
import os
from typing import Dict, List

STORE_PATH = os.path.join("data", "watchlist.json")


def load_store() -> Dict:
    if os.path.exists(STORE_PATH):
        try:
            with open(STORE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"movies": [], "comics": [], "series": [], "watched": []}


def save_store(store: Dict) -> None:
    os.makedirs(os.path.dirname(STORE_PATH), exist_ok=True)
    with open(STORE_PATH, "w", encoding="utf-8") as f:
        json.dump(store, f, indent=2)


def toggle_item(store: Dict, bucket: str, item_id: str) -> Dict:
    items: List[str] = store.get(bucket, [])
    if item_id in items:
        items.remove(item_id)
    else:
        items.append(item_id)
    store[bucket] = items
    save_store(store)
    return store
