
from preprocessing import DataPreprocessor
from product_utils import format_product

from query_config import (
    SKIN_TYPE_SYNONYMS,
    SKIN_CONCERN_SYNONYMS,
    ACTIVE_INGREDIENTS
)

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RecommendationEngine:

    # ==========================================================
    # Initialization
    # ==========================================================

    def __init__(self):
        print("Loading SkinMatch Recommendation Engine")

        self.processor = DataPreprocessor()
        self.df = self.processor.preprocess().reset_index(drop=True)

        print(f"Loaded {len(self.df)} skincare products")

        if "combined_features" not in self.df.columns:
            raise ValueError(
                "The 'combined_features' column is missing."
            )

        self.df["combined_features"] = (
            self.df["combined_features"]
            .fillna("")
            .astype(str)
        )

        self.vectorizer = TfidfVectorizer(
            lowercase=False,
            tokenizer=str.split,
            preprocessor=None,
            token_pattern=None,
            ngram_range=(1, 2),
            min_df=1,
            sublinear_tf=True,
            norm="l2"
        )

        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.df["combined_features"]
        )

        print("TF-IDF matrix built successfully.")

    # ==========================================================
    # Query Configuration Helpers
    # ==========================================================

    @staticmethod
    def normalize_key(value):
        """Normalize labels for configuration lookup."""

        return (
            str(value)
            .strip()
            .lower()
            .replace("-", " ")
        )

    @classmethod
    def get_config_values(cls, config, key):
        """Retrieve configuration values using normalized labels."""

        normalized_key = cls.normalize_key(key)

        for config_key, values in config.items():
            if cls.normalize_key(config_key) == normalized_key:
                return values

        return []

    # ==========================================================
    # Query Expansion
    # ==========================================================

    def build_query(self, skin_type, skin_concern):

        skin_type = str(skin_type).strip().lower()

        # Support a single concern or multiple concerns.
        if isinstance(skin_concern, (list, tuple, set)):
            concerns = [
                str(concern).strip().lower()
                for concern in skin_concern
                if str(concern).strip()
            ]
        else:
            concerns = [
                str(skin_concern).strip().lower()
            ]

        query_terms = []

        # 1. User-selected skin type.
        query_terms.append(skin_type)

        # 2. Skin type synonyms.
        query_terms.extend(
            self.get_config_values(
                SKIN_TYPE_SYNONYMS,
                skin_type
            )
        )

        # 3. User-selected skin concerns.
        query_terms.extend(concerns)

        # 4. Skin concern synonyms and active ingredients.
        for concern in concerns:

            query_terms.extend(
                self.get_config_values(
                    SKIN_CONCERN_SYNONYMS,
                    concern
                )
            )

            query_terms.extend(
                self.get_config_values(
                    ACTIVE_INGREDIENTS,
                    concern
                )
            )

        # 5. Clean and tokenize the expanded query.
        query = " ".join(query_terms)

        query = self.processor.clean_text(query)
        tokens = self.processor.tokenize(query)

        return " ".join(tokens)

    # ==========================================================
    # Recommendation
    # ==========================================================

    def recommend(
        self,
        skin_type,
        skin_concern,
        show_similarity=True
    ):

        # 1. Build the expanded query from the user's input.
        query = self.build_query(
            skin_type,
            skin_concern
        )

        # 2. Transform the query using the fitted TF-IDF vectorizer.
        query_vector = self.vectorizer.transform(
            [query]
        )

        # 3. Calculate cosine similarity for every product.
        similarity_scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        # 4. Attach each product's individual similarity score.
        candidate_df = self.df.copy()
        candidate_df["similarity"] = similarity_scores

        # 5. Rank products by cosine similarity.
        candidate_df = candidate_df.sort_values(
            by="similarity",
            ascending=False
        )

        # 6. Select the highest-scoring product in each category.
        recommendations = {}

        categories = [
            "Facewash",
            "Moisturizer",
            "Sunscreen"
        ]

        for category in categories:

            category_df = candidate_df[
                candidate_df["Product_Category"]
                .astype(str)
                .str.strip()
                .str.lower()
                == category.lower()
            ]

            if category_df.empty:
                continue

            top_product = category_df.iloc[0]

            # Format the recommended product.
            result = format_product(top_product)

            # Include this product's cosine similarity score.
            if show_similarity:
                result["similarity"] = round(
                    float(top_product["similarity"]),
                    4
                )

            recommendations[category.lower()] = result

        # Return individual product results without any average score.
        return recommendations

    # ==========================================================
    # Debug
    # ==========================================================

    def debug(
        self,
        skin_type,
        skin_concern,
        top_n=10
    ):

        query = self.build_query(
            skin_type,
            skin_concern
        )

        query_vector = self.vectorizer.transform(
            [query]
        )

        similarity_scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        debug_df = self.df.copy()
        debug_df["similarity"] = similarity_scores

        debug_df = debug_df.sort_values(
            by="similarity",
            ascending=False
        )

        columns = [
            "Product_Name",
            "Product_Category",
            "Skin_Type",
            "Skin_Concern",
            "similarity"
        ]

        return debug_df[
            columns
        ].head(top_n)