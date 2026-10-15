from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from recommendation import RecommendationEngine


# ==========================================
# Load Recommendation Engine (sekali saat startup)
# ==========================================

engine = RecommendationEngine(
    "data/datasetskincareta.xlsx"
)


# ==========================================
# FastAPI
# ==========================================

app = FastAPI(
    title="SkinMatch Recommendation API",
    version="1.0"
)


# ==========================================
# CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # saat development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# Request Model
# ==========================================

class RecommendationRequest(BaseModel):

    skin_type: str

    skin_concern: str


# ==========================================
# Home
# ==========================================

@app.get("/")

def home():

    return {

        "message": "SkinMatch API Running"

    }


# ==========================================
# Recommendation
# ==========================================

@app.post("/recommend")
def recommend(request: RecommendationRequest):
    result = engine.recommend(
        request.skin_type,
        request.skin_concern
    )

    similarities = [
        product["similarity"]
        for product in result.values()
        if product is not None and "similarity" in product
    ]

    average_similarity = (
        sum(similarities) / len(similarities)
        if similarities
        else 0
    )

    result["_summary"] = {
        "average_similarity": round(average_similarity, 4),
        "average_match_percentage": round(
            average_similarity * 100, 2
        ),
        "product_count": len(similarities)
    }

    return result