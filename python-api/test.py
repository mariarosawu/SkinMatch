from recommendation import RecommendationEngine

engine = RecommendationEngine(
    "data/datasetskincareta.xlsx"
)

print("=" * 50)

result = engine.recommend(

    "Dry",

    "Damaged Barrier"

)

print(result)