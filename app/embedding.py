import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import onnxruntime as ort
import sentencepiece as spm

REPO_ID = "thongbuind/SAI-Embedding-int8-onnx_100M"
GEMMA_REPO = "onnx-community/embeddinggemma-300m-ONNX"
ROOT = Path(__file__).resolve().parents[1]
MODELS_ROOT = ROOT / "models"
MODEL_DIR = MODELS_ROOT / "sai-embedding"
GEMMA_DIR = MODELS_ROOT / "embeddinggemma-300m-q4"
REQUIRED_FILES = ("model.onnx", "tokenizer.model", "config.json")
GEMMA_FILES = ("onnx/model_q4.onnx", "onnx/model_q4.onnx_data", "tokenizer.model")
GEMMA_BENCH = {
    "model": "EmbeddingGemma 300M Q4",
    "onnx": "onnx/model_q4.onnx",
    "tokenizer": "tokenizer.model",
    "output": "sentence_embedding",
    "lowercase": False,
    "d_model": 768,
    "mrl_dims": [768, 512, 256, 128],
    "query_prefix": "task: search result | query: ",
    "passage_prefix": "title: none | text: ",
    "pad_id": 0,
    "bos_id": 2,
    "eos_id": 1,
    "query_max_tokens": 512,
    "passage_max_tokens": 2048,
}


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _catalog_from(path: Path, config: dict) -> dict:
    dims = config.get("mrl_dims") or [config.get("d_model")]
    return {
        "id": path.name,
        "name": config.get("model") or path.name,
        "dims": dims,
        "prefix": config.get("passage_prefix", ""),
    }


def discover_models() -> list[dict]:
    if not MODELS_ROOT.is_dir():
        return []
    found = []
    for path in sorted(MODELS_ROOT.iterdir()):
        if not path.is_dir() or path.name.startswith("."):
            continue
        bench_path = path / "bench.json"
        if bench_path.is_file():
            config = _read_json(bench_path)
            onnx_path = path / config["onnx"]
            tokenizer_path = path / config["tokenizer"]
            if onnx_path.is_file() and tokenizer_path.is_file():
                found.append(_catalog_from(path, config))
            continue
        if all((path / name).is_file() for name in REQUIRED_FILES):
            found.append(_catalog_from(path, _read_json(path / "config.json")))
    return found


class Embedder:
    def __init__(self, model_dir: Path) -> None:
        self.model_dir = model_dir
        self.session: ort.InferenceSession | None = None
        self.sp: spm.SentencePieceProcessor | None = None
        self.config: dict | None = None
        self.error: str | None = None

    @property
    def ready(self) -> bool:
        return self.session is not None

    def load(self) -> None:
        bench_path = self.model_dir / "bench.json"
        if bench_path.is_file():
            config = _read_json(bench_path)
            model_path = self.model_dir / config["onnx"]
            tokenizer_path = self.model_dir / config["tokenizer"]
        else:
            config = {}
            model_path = self.model_dir / "model.onnx"
            tokenizer_path = self.model_dir / "tokenizer.model"
            config_path = self.model_dir / "config.json"
            if config_path.is_file():
                config = _read_json(config_path)
        if not model_path.is_file() or not tokenizer_path.is_file() or not config:
            self.session = None
            self.error = f"Chưa có model {self.model_dir.name}."
            return
        self.config = config
        self.sp = spm.SentencePieceProcessor(model_file=str(tokenizer_path))
        self.session = ort.InferenceSession(str(model_path), providers=["CPUExecutionProvider"])
        self.error = None

    def encode(self, texts: list[str], kind: str, dim: int) -> np.ndarray:
        if not self.ready or self.config is None or self.sp is None or self.session is None:
            raise RuntimeError(self.error or "Model embedding chưa được tải")
        if kind == "query":
            prefix = self.config["query_prefix"]
            max_len = int(self.config["query_max_tokens"])
        elif kind == "passage":
            prefix = self.config["passage_prefix"]
            max_len = int(self.config["passage_max_tokens"])
        else:
            raise ValueError("kind phải là query hoặc passage")
        allowed = self.config["mrl_dims"]
        if dim not in allowed:
            raise ValueError(f"dim phải là một trong {allowed}")

        ids = []
        for text in texts:
            normalized = re.sub(
                r"\s+",
                " ",
                unicodedata.normalize("NFC", prefix + text),
            ).strip()
            if self.config.get("lowercase", True):
                normalized = normalized.lower()
            pieces = self.sp.encode(normalized)[: max_len - 2]
            ids.append([self.config["bos_id"], *pieces, self.config["eos_id"]])

        width = max(len(seq) for seq in ids)
        input_ids = np.full((len(ids), width), self.config["pad_id"], dtype=np.int64)
        mask = np.zeros_like(input_ids)
        for row, seq in enumerate(ids):
            input_ids[row, : len(seq)] = seq
            mask[row, : len(seq)] = 1

        feeds = {"input_ids": input_ids, "attention_mask": mask}
        output_name = self.config.get("output")
        if output_name:
            (out,) = self.session.run([output_name], feeds)
        else:
            (out,) = self.session.run(None, feeds)
        out = np.asarray(out[:, :dim], dtype=np.float32)
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(norms, 1e-12)


def download() -> Path:
    from huggingface_hub import snapshot_download

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    snapshot_download(REPO_ID, local_dir=str(MODEL_DIR))
    return MODEL_DIR


def download_gemma() -> Path:
    from huggingface_hub import hf_hub_download

    GEMMA_DIR.mkdir(parents=True, exist_ok=True)
    for name in GEMMA_FILES:
        hf_hub_download(GEMMA_REPO, name, local_dir=str(GEMMA_DIR))
    (GEMMA_DIR / "bench.json").write_text(
        json.dumps(GEMMA_BENCH, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return GEMMA_DIR


def download_all() -> list[Path]:
    return [download(), download_gemma()]
