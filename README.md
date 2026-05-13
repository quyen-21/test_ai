# VirtuSpace FastAPI Layout Service v3

Bản này đã bỏ phụ thuộc vào model Torch/joblib cũ ở runtime layout chính và chuyển sang:

**Rule + Template + Shapely + Scoring**

Mục tiêu: BE recommend JSON không đổi, FastAPI tự normalize, lọc sản phẩm, tạo nhiều layout candidates, sửa collision bằng Shapely và chọn layout có score cao nhất.

## Chạy local

```bash
cd fastapi_service_v2
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate  # macOS/Linux
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8002 --reload
```

## Endpoint chính

```http
POST http://localhost:8002/api/ai/layout/generate
Content-Type: application/json
```

Payload giữ nguyên dạng BE/recommender hiện tại:

```json
{
  "room": {
    "widthM": 10,
    "lengthM": 12,
    "heightM": 4,
    "type": "living_room",
    "style": "Hiện đại"
  },
  "recommendation": {
    "products": []
  },
  "topK": 8
}
```

## Response quan trọng

BE/FE có thể đọc:

- `items`: tương thích format cũ
- `layout.items`: format mới rõ hơn
- `layout.score`: điểm layout
- `layout.focalWall`, `layout.layoutAxis`, `layout.activeZone`: quyết định bố cục
- `warnings`: cảnh báo thiếu category hoặc phòng lớn ít đồ
- `rejected`: sản phẩm bị loại và lý do

## Config Spring BE

```properties
ai.layout.url=http://localhost:8002/api/ai/layout/generate
```

Nếu deploy Render:

```properties
ai.layout.url=https://<fastapi-render-url>/api/ai/layout/generate
```
