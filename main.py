from typing import Any, Dict, Optional
import json
import traceback

from fastapi import FastAPI, Form, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from inference import finalize_layout

app = FastAPI(
    title="VirtuSpace AI Layout Service",
    version="3.0.0-rule-template-shapely-scoring",
    description="Layout service using Rule + Template + Shapely + Scoring. Keeps BE recommendation JSON unchanged.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "ok": True,
        "service": "VirtuSpace AI Layout Service",
        "version": "3.0.0",
        "engine": "rule_template_shapely_scoring_v1",
        "layoutEndpoint": "/api/ai/layout/generate",
    }


@app.get("/health")
def health():
    return {"ok": True, "engine": "rule_template_shapely_scoring_v1"}


@app.post("/api/ai/layout/generate")
def generate_layout(payload: Dict[str, Any]):
    return finalize_layout(payload)


@app.post("/api/ai/layout/generate-from-recommendation")
def generate_layout_from_recommendation(payload: Dict[str, Any]):
    return finalize_layout(payload)


@app.post("/api/ai/layout/generate-debug")
def generate_layout_debug(payload: Dict[str, Any]):
    try:
        return finalize_layout(payload)
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": str(e), "traceback": traceback.format_exc()},
        )


@app.post("/api/v1/recommend")
async def recommend_compat(
    room_type: str = Form("living_room"),
    style: str = Form("modern"),
    width: float = Form(4.0),
    length: float = Form(5.0),
    height: float = Form(2.8),
    furniture_density: str = Form("medium"),
    gender: str = Form(""),
    age: int = Form(25),
    user_id: str = Form(""),
    products_json: str = Form("[]"),
    image: Optional[UploadFile] = File(None),
):
    """Compatibility endpoint only.

    This does not replace the external recommender. It exists so old Postman tests do not fail
    when they send multipart/form-data to this FastAPI service by mistake.
    """
    try:
        products = json.loads(products_json) if products_json else []
        if not isinstance(products, list):
            products = []
    except Exception:
        products = []

    payload = {
        "room": {
            "type": room_type,
            "room_type": room_type,
            "style": style,
            "widthM": width,
            "lengthM": length,
            "heightM": height,
        },
        "furnitureDensity": furniture_density,
        "recommendation": {"products": products},
        "topK": 8,
    }
    layout_result = finalize_layout(payload)
    return {
        "analysis": {
            "reasoning": "Compatibility response: external recommender should still provide products; this endpoint only builds layout if products_json is supplied.",
            "imageAnalysis": {
                "dominantColors": [],
                "colorTone": style,
                "detectedStyle": style,
                "lightingType": "",
                "existingFurnitureCategories": [],
            },
        },
        "products": products,
        "layout": layout_result,
    }
