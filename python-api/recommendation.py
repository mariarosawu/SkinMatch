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

    def __init__(self, file_path):

        print("======================================")
        print("Loading SkinMatch Recommendation Engine")
        print("======================================")

        self.processor = DataPreprocessor(file_path)

        # Reset index agar posisi produk konsisten
        # dengan baris pada TF-IDF matrix.
        self.df = self.processor.preprocess().reset_index(drop=True)

        print(f"Loaded {len(self.df)} skincare products")

        if "combined_features" not in self.df.columns:
            raise ValueError(
                "Kolom 'combined_features' tidak ditemukan. "
                "Pastikan preprocessing menggabungkan fitur "
                "produk, skin type, skin concern, dan ingredients."
            )

        # Pastikan fitur produk tidak kosong.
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

        print("Building TF-IDF Matrix...")

        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.df["combined_features"]
        )

        print("Recommendation Engine Ready")
        print("======================================")

    # ==========================================================
    # Query Expansion
    # ==========================================================

    def build_query(self, skin_type, skin_concern):

        skin_type = str(skin_type).strip().lower()
        skin_concern = str(skin_concern).strip().lower()

        query_terms = []

        # 1. Input skin type
        query_terms.append(skin_type)

        # 2. Input skin concern
        query_terms.append(skin_concern)

        # 3. Sinonim skin type
        query_terms.extend(
            SKIN_TYPE_SYNONYMS.get(skin_type, [])
        )

        # 4. Sinonim skin concern
        query_terms.extend(
            SKIN_CONCERN_SYNONYMS.get(skin_concern, [])
        )

        # 5. Kandidat active ingredients berdasarkan concern
        query_terms.extend(
            ACTIVE_INGREDIENTS.get(skin_concern, [])
        )

        # Gabungkan seluruh istilah menjadi query.
        query = " ".join(query_terms)

        # Gunakan preprocessing yang sama dengan data produk.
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

        # 1. Bangun query dari input pengguna.
        query = self.build_query(
            skin_type,
            skin_concern
        )

        # 2. Ubah query menjadi vektor TF-IDF.
        query_vector = self.vectorizer.transform(
            [query]
        )

        # 3. Hitung cosine similarity terhadap seluruh produk.
        similarity = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        # 4. Simpan skor kemiripan.
        candidate_df = self.df.copy()
        candidate_df["similarity"] = similarity

        # 5. Urutkan produk dari skor tertinggi.
        candidate_df = candidate_df.sort_values(
            by="similarity",
            ascending=False
        )

        # 6. Ambil produk dengan skor tertinggi
        # pada setiap kategori yang tersedia.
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

            # Format informasi produk.
            result = format_product(top_product)

            # Tambahkan skor jika diperlukan.
            if show_similarity:
                result["similarity"] = round(
                    float(top_product["similarity"]),
                    4
                )

            recommendations[category.lower()] = result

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

        # Bangun query yang sama dengan proses rekomendasi.
        query = self.build_query(
            skin_type,
            skin_concern
        )

        query_vector = self.vectorizer.transform(
            [query]
        )

        # Bandingkan query dengan seluruh produk.
        similarity = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        debug_df = self.df.copy()
        debug_df["similarity"] = similarity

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