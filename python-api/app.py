from typing import List, Union

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from recommendation import RecommendationEngine


# ==========================================================
# Initialize Recommendation Engine
# ==========================================================

engine = RecommendationEngine()


# ==========================================================
# FastAPI Application
# ==========================================================

app = FastAPI(
    title="SkinMatch Recommendation API",
    version="1.0"
)


# ==========================================================
# CORS Configuration
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Development only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================================
# Request Model
# ==========================================================

class RecommendationRequest(BaseModel):
    skin_type: str
    # A single string stays valid; a list of concerns is also accepted.
    skin_concern: Union[str, List[str]]
    # Optional actives the user explicitly wants.
    active_ingredients: List[str] = []


# ==========================================================
# Home Endpoint
# ==========================================================

@app.get("/")
def home():
    return {
        "message": "SkinMatch API Running"
    }


# ==========================================================
# Recommendation Endpoint
# ==========================================================

@app.post("/recommend")
def recommend(request: RecommendationRequest):

    skin_type = request.skin_type.strip()

    if isinstance(request.skin_concern, list):
        skin_concern = [c.strip() for c in request.skin_concern if c.strip()]
        has_concern = bool(skin_concern)
    else:
        skin_concern = request.skin_concern.strip()
        has_concern = bool(skin_concern)

    if not skin_type or not has_concern:
        raise HTTPException(
            status_code=422,
            detail="skin_type and skin_concern must not be empty."
        )

    # All similarity computation happens inside the engine.
    active_ingredients = [
        a.strip() for a in request.active_ingredients if a and a.strip()
    ]

    return engine.recommend(
        skin_type,
        skin_concern,
        active_ingredients=active_ingredients
    )