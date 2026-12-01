# Model local

`sai-embedding/` là bản ONNX int8 của `thongbuind/SAI-Embedding-int8-onnx_100M`.

`embeddinggemma-300m-q4/` là bản ONNX Q4 của `onnx-community/embeddinggemma-300m-ONNX` (`onnx/model_q4.onnx` cùng `onnx/model_q4.onnx_data`).

Cả hai được tải bằng `./scripts/download-embedding.sh`.

Thư mục model tải về được gitignore. File này giữ chỗ cho thư mục `models/` trên git.