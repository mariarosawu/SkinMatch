"""
recommendation.py
Content-Based Filtering dengan One-Hot Encoding dan cosine similarity
per atribut:
    v = vektor jenis kulit      (one-hot)
    x = vektor masalah kulit    (one-hot)
    z = vektor kandungan aktif  (one-hot, 16 kandungan pilihan pengguna)

Bobot token = 1 jika token dimiliki, 0 jika tidak (One-Hot Encoding).

Aturan rekomendasi:
    1. Saring produk dengan cos_v > 0 (cocok jenis kulit).
    2. Urutkan dari cos_x + cos_z terbesar (nilai sama: urutan data tetap).
    3. Ambil Top-N per kategori.

Setiap request mencetak langkah-langkah proses backend ke terminal
(matikan dengan environment variable SKINMATCH_TRACE=0).
"""
import os

import numpy as np

from preprocessing import Preprocessor, slug, split_values, as_list, normalize_phrase
from query_config import TOP_N, USER_ACTIVE_OPTIONS

CATEGORIES = ["Facewash", "Moisturizer", "Sunscreen"]
FIELDS = ["type", "concern", "active"]
TRACE = os.getenv("SKINMATCH_TRACE", "1") != "0"
LINE = "=" * 78


def log(text=""):
    if TRACE:
        print(text, flush=True)


def fmt_vec(vector, vocab, prefix):
    """Tampilkan vektor one-hot: deret 0/1 dan token yang bernilai 1."""
    ones = [vocab[i].replace(prefix, "") for i, v in enumerate(vector) if v]
    bits = "".join(str(int(v)) for v in vector)
    return f"[{bits}]  -> 1 pada: {', '.join(ones) if ones else '(tidak ada)'}"


class RecommendationEngine:
    def __init__(self, top_n=TOP_N, dataframe=None):
        self.top_n = top_n
        self.p = Preprocessor()
        self.vocab = {
            "type": self.p.type_vocab,
            "concern": self.p.concern_vocab,
            # Hanya 16 kandungan aktif yang bisa dipilih pengguna di website
            # (USER_ACTIVE_OPTIONS = config/active_ingredients.php), urutan sama.
            "active": [f"active_{slug(normalize_phrase(a))}" for a in USER_ACTIVE_OPTIONS],
        }
        unknown = [t for t in self.vocab["active"]
                   if t.replace("active_", "").replace("_", " ") not in self.p.known_actives]
        if unknown:
            raise RuntimeError(f"Kandungan aktif tidak dikenali preprocessing: {unknown}")
        self.df = dataframe if dataframe is not None else self.p.load_data()
        self.N = len(self.df)
        self.matrix = {f: self.build_product_matrix(f) for f in FIELDS}
        log(LINE)
        log("SkinMatch engine siap (One-Hot Encoding + Cosine Similarity)")
        log(f"  Jumlah produk          : {self.N}")
        for f in FIELDS:
            log(f"  Dimensi vektor {f:<8}: {len(self.vocab[f])}  (matriks {self.matrix[f].shape})")
        log(LINE)

    # ---------- vektor one-hot ----------
    def to_vector(self, field, tokens):
        """Bobot = 1 jika token ada, 0 jika tidak."""
        owned = set(tokens)
        return np.array([1.0 if t in owned else 0.0 for t in self.vocab[field]])

    def build_product_matrix(self, field):
        return np.vstack([self.to_vector(field, t) for t in self.df[f"{field}_tokens"]])

    @staticmethod
    def cosine(matrix, query):
        """cos = (A . B) / (||A|| x ||B||); bernilai 0 jika salah satu panjang 0."""
        dot = matrix @ query
        norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(query)
        with np.errstate(divide="ignore", invalid="ignore"):
            result = np.where(norms > 0, dot / norms, 0.0)
        return result

    # ---------- trace helpers ----------
    def trace_preprocessing(self, skin_type, skin_concern, active_ingredients, tokens):
        log("\n" + LINE)
        log("LANGKAH 1 - INPUT PENGGUNA")
        log(LINE)
        log(f"  Jenis kulit      : {skin_type}")
        log(f"  Masalah kulit    : {as_list(skin_concern)}")
        log(f"  Kandungan aktif  : {as_list(active_ingredients) or '(tidak dipilih)'}")

        log("\n" + LINE)
        log("LANGKAH 2 - PREPROCESSING (case folding, hapus simbol, split, sinonim -> token)")
        log(LINE)
        log(f"  Jenis kulit   '{skin_type}' -> {tokens['type']}")
        for c in as_list(skin_concern):
            parts = split_values(c)
            mapped = [f"concern_{slug(self.p.canonical_concern(x))}" for x in parts]
            log(f"  Masalah kulit '{c}' -> normalisasi {parts} -> {mapped}")
        for a in as_list(active_ingredients):
            log(f"  Kandungan     '{a}' -> normalisasi {split_values(a)} -> {self.p.active_tokens(a)}")
        log("  Token akhir pengguna:")
        for k, v in tokens.items():
            log(f"    {k:<8}: {v}")

    def trace_vectors(self, user_vectors):
        log("\n" + LINE)
        log("LANGKAH 3 - ONE-HOT ENCODING VEKTOR PENGGUNA (1 = dimiliki, 0 = tidak)")
        log(LINE)
        names = {"v": ("type", "type_"), "x": ("concern", "concern_"), "z": ("active", "active_")}
        for key, (field, prefix) in names.items():
            vec = user_vectors[key]
            log(f"  {key} ({field}, {len(vec)} dimensi, |{key}| = {np.linalg.norm(vec):.4f})")
            log(f"     {fmt_vec(vec, self.vocab[field], prefix)}")

    def trace_example(self, row_idx, user_vectors):
        """Contoh perhitungan cosine lengkap untuk satu produk."""
        row = self.df.iloc[row_idx]
        log(f"\n  Contoh perhitungan untuk produk: {row['Product_Name']} ({row['Product_Category']})")
        names = {"v": ("type", "type_"), "x": ("concern", "concern_"), "z": ("active", "active_")}
        for key, (field, prefix) in names.items():
            a = self.matrix[field][row_idx]
            b = user_vectors[key]
            dot, na, nb = float(a @ b), float(np.linalg.norm(a)), float(np.linalg.norm(b))
            cos = dot / (na * nb) if na * nb > 0 else 0.0
            log(f"    Produk {key}: {fmt_vec(a, self.vocab[field], prefix)}")
            log(f"    cos_{key} = (P.U) / (|P| x |U|) = {dot:.0f} / ({na:.4f} x {nb:.4f}) = {cos:.4f}")

    def trace_all_products(self, scored):
        """Similarity input pengguna terhadap SELURUH produk (tanpa dipotong)."""
        if not TRACE:
            return
        width = max(20, int(scored["Product_Name"].astype(str).str.len().max()))
        log(f"\n  Hasil cosine similarity input pengguna terhadap SEMUA {self.N} produk:")
        for category in CATEGORIES:
            rows = scored[scored["Product_Category"].str.lower() == category.lower()]
            rows = rows.sort_values(by="rank_score", ascending=False, kind="mergesort")
            log(f"\n  [{category}] {len(rows)} produk (urut dari skor terbesar)")
            log(f"    {'No':>4}  {'Produk':<{width}}  {'cos_v':>6} {'cos_x':>6} {'cos_z':>6} {'skor':>6}  status")
            for i, (_, r) in enumerate(rows.iterrows(), start=1):
                status = "lolos" if r["cos_v"] > 0 else "tidak lolos (jenis kulit tidak cocok)"
                log(f"    {i:>4}  {str(r['Product_Name']):<{width}}  "
                    f"{r['cos_v']:>6.4f} {r['cos_x']:>6.4f} {r['cos_z']:>6.4f} {r['rank_score']:>6.4f}  {status}")

    # ---------- rekomendasi ----------
    def recommend(self, skin_type, skin_concern, active_ingredients=None):
        active_ingredients = active_ingredients or []
        tokens = self.p.user_tokens(skin_type, skin_concern, active_ingredients)
        self.trace_preprocessing(skin_type, skin_concern, active_ingredients, tokens)

        user_vectors = {
            "v": self.to_vector("type", tokens["type"]),
            "x": self.to_vector("concern", tokens["concern"]),
            "z": self.to_vector("active", tokens["active"]),
        }
        self.trace_vectors(user_vectors)

        scored = self.df.copy()
        scored["cos_v"] = self.cosine(self.matrix["type"], user_vectors["v"])
        scored["cos_x"] = self.cosine(self.matrix["concern"], user_vectors["x"])
        scored["cos_z"] = self.cosine(self.matrix["active"], user_vectors["z"])
        scored["rank_score"] = scored["cos_x"] + scored["cos_z"]

        log("\n" + LINE)
        log(f"LANGKAH 4 - COSINE SIMILARITY ({self.N} produk x 3 atribut)")
        log(LINE)
        log("  cos(P,U)   = sum(P_i x U_i) / (sqrt(sum P_i^2) x sqrt(sum U_i^2))")
        log("  rank_score = cos_x (masalah kulit) + cos_z (kandungan aktif)")
        eligible = scored[scored["cos_v"] > 0]
        best = int((eligible if len(eligible) else scored)["rank_score"].idxmax())
        self.trace_example(best, user_vectors)
        self.trace_all_products(scored)

        log("\n" + LINE)
        log(f"LANGKAH 5 - FILTER cos_v > 0, URUTKAN rank_score, AMBIL TOP-{self.top_n} PER KATEGORI")
        log(LINE)

        width = max(20, int(scored["Product_Name"].astype(str).str.len().max()))
        result = {}
        for category in CATEGORIES:
            in_cat = scored[scored["Product_Category"].str.lower() == category.lower()]
            candidates = in_cat[in_cat["cos_v"] > 0].sort_values(
                by="rank_score", ascending=False, kind="mergesort"
            )
            top = candidates.head(self.top_n)
            log(f"\n  [{category}] {len(in_cat)} produk -> {len(candidates)} lolos filter jenis kulit")
            log(f"    {'#':>2}  {'Produk':<{width}} {'cos_v':>6} {'cos_x':>6} {'cos_z':>6} {'skor':>6}")
            for rank, (_, r) in enumerate(top.iterrows(), start=1):
                log(f"    {rank:>2}  {str(r['Product_Name']):<{width}} "
                    f"{r['cos_v']:>6.4f} {r['cos_x']:>6.4f} {r['cos_z']:>6.4f} {r['rank_score']:>6.4f}")
            result[category.lower()] = [
                self.format_product(row, rank, bool(tokens["active"]))
                for rank, (_, row) in enumerate(top.iterrows(), start=1)
            ]

        log("\n" + LINE)
        log("LANGKAH 6 - HASIL DIKIRIM KE WEBSITE (JSON) - sama dengan tabel di atas")
        log(LINE + "\n")

        result["_summary"] = {
            "user_tokens": tokens,
            "top_n": self.top_n,
            "active_selected": bool(tokens["active"]),
        }
        return result

    @staticmethod
    def format_product(row, rank, active_selected):
        similarity = {
            "skin_type": round(float(row["cos_v"]), 4),
            "skin_concern": round(float(row["cos_x"]), 4),
        }
        if active_selected:
            similarity["active_ingredients"] = round(float(row["cos_z"]), 4)
        return {
            "rank": rank,
            "id": int(row["Id"]) if "Id" in row else None,
            "product_name": row["Product_Name"],
            "category": row["Product_Category"],
            "skin_type": row["Skin_Type"],
            "skin_concern": row["Skin_Concern"],
            "active_ingredients": row["Active_Ingredients"],
            "similarity": similarity,
        }
