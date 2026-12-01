import asyncio
import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.embedding import MODELS_ROOT, Embedder, discover_models

STATIC = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.embedders = {}
    yield


app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory=STATIC), name="static")


class EmbedRequest(BaseModel):
    model: str
    first: str | None = None
    second: str | None = None
    dim: int = 768


def _vector_payload(vector) -> dict:
    values = [round(float(item), 6) for item in vector]
    return {"dim": len(values), "preview": values[:8], "vector": values}


@app.get("/")
async def index():
    return FileResponse(STATIC / "index.html")


def _embedder(model_id: str) -> Embedder:
    catalog = {item["id"]: item for item in discover_models()}
    if model_id not in catalog:
        raise HTTPException(400, "Model không có trong danh sách")
    loaded: dict[str, Embedder] = app.state.embedders
    embedder = loaded.get(model_id)
    if embedder is None:
        embedder = Embedder(MODELS_ROOT / model_id)
        embedder.load()
        loaded[model_id] = embedder
    if not embedder.ready:
        raise HTTPException(503, embedder.error or "Model embedding chưa sẵn sàng")
    return embedder


@app.get("/api/models")
async def api_models():
    return discover_models()


@app.get("/api/health")
async def api_health():
    models = discover_models()
    if not models:
        return {"ready": False, "detail": "Chưa có model embedding. Hãy chạy: ./scripts/download-embedding.sh"}
    return {"ready": True, "detail": None}


@app.post("/api/embed")
async def api_embed(body: EmbedRequest):
    embedder = _embedder(body.model)
    first = body.first.strip() if body.first else ""
    second = body.second.strip() if body.second else ""
    texts = [text for text in (first, second) if text]
    if not texts:
        raise HTTPException(400, "Cần ít nhất một câu")

    started = time.perf_counter()
    try:
        vectors = await asyncio.to_thread(embedder.encode, texts, "passage", body.dim)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    elapsed = int((time.perf_counter() - started) * 1000)

    payload: dict = {
        "model": body.model,
        "dim": body.dim,
        "prefix": embedder.config["passage_prefix"],
        "elapsed_ms": elapsed,
    }
    cursor = 0
    if first:
        payload["first"] = _vector_payload(vectors[cursor])
        cursor += 1
    if second:
        payload["second"] = _vector_payload(vectors[cursor])
    if first and second:
        payload["cosine"] = round(float(vectors[0] @ vectors[1]), 6)
    return payload
