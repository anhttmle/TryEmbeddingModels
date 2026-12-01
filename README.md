# Embedding

Web app local để đổi câu thành embedding và so sánh hai câu. Trọng số không nằm trong git. Script tải về:

- `models/sai-embedding/` — `thongbuind/SAI-Embedding-int8-onnx_100M`, ONNX int8, khoảng 132 MB. Tiền tố văn bản: `văn bản: `.
- `models/embeddinggemma-300m-q4/` — `onnx-community/embeddinggemma-300m-ONNX`, bản Q4 (`onnx/model_q4.onnx` và `onnx/model_q4.onnx_data`), khoảng 188 MB. Tiền tố văn bản: `title: none | text: `.

Trên Intel Mac, dùng Python 3.12: `onnxruntime` không còn wheel cho Python 3.14.

## Chạy

Tải model một lần (khoảng 320 MB):

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
chmod +x scripts/download-embedding.sh
./scripts/download-embedding.sh
```

App tại http://127.0.0.1:8000

```bash
source .venv/bin/activate
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Dropdown Model liệt kê các thư mục ONNX trong `models/`. Cả hai câu được encode với tiền tố văn bản của model đang chọn. Khi đủ hai câu, app trả cosine. Có thể bỏ trống câu 2 nếu chỉ cần embedding của một câu.
