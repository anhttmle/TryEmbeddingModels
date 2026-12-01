import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import onnxruntime as ort
import sentencepiece as spm

REPO_ID = "thongbuind/SAI-Embedding-int8-onnx_100M"
ROOT = Path(__file__).resolve().parents[1]
MODELS_ROOT = ROOT / "models"
MODEL_DIR = MODELS_ROOT / "sai-embedding"
REQUIRED_FILES = ("model.onnx", "tokenizer.model", "config.json")


def discover_models() -> list[dict]:
    if not MODELS_ROOT.is_dir():
        return []
    found = []
    for path in sorted(MODELS_ROOT.iterdir()):
        if not path.is_dir() or not all((path / name).is_file() for name in REQUIRED_FILES):
            continue
        config = json.loads((path / "config.json").read_text(encoding="utf-8"))
        dims = config.get("mrl_dims") or [config.get("d_model")]
        found.append(
            {
                "id": path.name,
                "name": config.get("model") or path.name,
                "dims": dims,
                "prefix": config.get("passage_prefix", ""),
            }
        )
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
        model_path = self.model_dir / "model.onnx"
        tokenizer_path = self.model_dir / "tokenizer.model"
        config_path = self.model_dir / "config.json"
        if not model_path.is_file() or not tokenizer_path.is_file() or not config_path.is_file():
            self.session = None
            self.error = f"Chưa có model {self.model_dir.name}."
            return
        self.config = json.loads(config_path.read_text(encoding="utf-8"))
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
            ).strip().lower()
            pieces = self.sp.encode(normalized)[: max_len - 2]
            ids.append([self.config["bos_id"], *pieces, self.config["eos_id"]])

        width = max(len(seq) for seq in ids)
        input_ids = np.full((len(ids), width), self.config["pad_id"], dtype=np.int64)
        mask = np.zeros_like(input_ids)
        for row, seq in enumerate(ids):
            input_ids[row, : len(seq)] = seq
            mask[row, : len(seq)] = 1

        (out,) = self.session.run(None, {"input_ids": input_ids, "attention_mask": mask})
        out = np.asarray(out[:, :dim], dtype=np.float32)
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(norms, 1e-12)


def download() -> Path:
    from huggingface_hub import snapshot_download

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    snapshot_download(REPO_ID, local_dir=str(MODEL_DIR))
    return MODEL_DIR
