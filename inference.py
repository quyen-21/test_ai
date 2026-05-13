"""Compatibility wrapper for old service code.

Spring BE can keep calling /api/ai/layout/generate with the same recommendation JSON.
The actual layout engine is now Rule + Template + Shapely + Scoring.
"""
from typing import Any, Dict
from layout_engine.engine import finalize_layout as _finalize_layout


def finalize_layout(payload: Dict[str, Any]) -> Dict[str, Any]:
    return _finalize_layout(payload)
