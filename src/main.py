from .store import save_item, get_item, store_size
from fastapi import FastAPI, HTTPException
import time

app = FastAPI()

@app.post("/items/{item_id}")
def create_item(item_id: str, payload: dict):
    start = time.perf_counter()

    save_item(item_id, payload)

    duration_ms = (time.perf_counter() - start) * 1000
    print(f"[Post] /item/{item_id} - Duration: {duration_ms:.6f} ms | size={store_size()}")

    return { "status": "success", "latency_ms": duration_ms }

@app.get("/items/{item_id}")
def read_item(item_id: str):
    start_time = time.perf_counter()

    item = get_item(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    
    duration_ms = (time.perf_counter() - start_time) * 1000
    print(f"[Get] /item/{item_id} - Duration: {duration_ms:.2f} ms | size={store_size()}")

    return { "item_id": item_id, "payload": item, "latency_ms": duration_ms }