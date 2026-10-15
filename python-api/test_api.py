from recommendation import RecommendationEngine

engine = RecommendationEngine("data/datasetskincareta.xlsx")

result = engine.recommend(
    "dry",
    "damaged barrier"
)

print(result)