"""
main.py
API FastAPI untuk sistem rekomendasi SkinMatch.
Jalankan: uvicorn main:app --host 127.0.0.1 --port 8001
"""
from typing import List, Optional, Union

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from query_config import USER_ACTIVE_OPTIONS
from recommendation import RecommendationEngine

app = FastAPI(title="SkinMatch Recommendation API")
engine = RecommendationEngine()


class RecommendationRequest(BaseModel):
    skin_type: str
    skin_concern: Union[str, List[str]]
    active_ingredients: Optional[Union[str, List[str]]] = None


def clean_list(value):
    if value is None:
        return []
    if isinstance(value, str):
        value = value.split(",")
    return [v.strip() for v in value if v and v.strip()]


@app.get("/active-options")
def active_options():
    """Daftar kandungan aktif yang bisa dipilih pengguna di form."""
    return USER_ACTIVE_OPTIONS


@app.post("/recommend")
def recommend(request: RecommendationRequest):
    skin_type = request.skin_type.strip()
    skin_concern = clean_list(request.skin_concern)
    active_ingredients = clean_list(request.active_ingredients)

    if not skin_type or not skin_concern:
        raise HTTPException(
            status_code=422,
            detail="skin_type and skin_concern must not be empty.",
        )

    unknown = [a for a in active_ingredients if a.lower() not in USER_ACTIVE_OPTIONS]
    if unknown:
        raise HTTPException(
            status_code=422,
            detail="Unknown active ingredients: " + ", ".join(unknown),
        )

    return engine.recommend(skin_type, skin_concern, active_ingredients)
