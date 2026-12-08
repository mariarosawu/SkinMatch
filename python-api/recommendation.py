"""
recommendation.py
Content-Based Filtering dengan One-Hot Encoding dan cosine similarity
per atribut:
    v = vektor jenis kulit      (one-hot)
    x = vektor masalah kulit    (one-hot)
    z = vektor kandungan aktif  (one-hot, 16 kandungan pilihan pengguna)

Bobot token = 1 jika token dimiliki, 0 jika tidak (One-Hot Encoding).

Aturan rekomendasi:
    1. Saring produk yang mencantumkan jenis kulit pengguna (type_match > 0).
    2. Gabungkan vektor v, x, z menjadi satu vektor, hitung satu cosine similarity,
       lalu urutkan dari similarity terbesar (nilai sama: urutan data tetap).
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
        # Vektor gabungan produk: [jenis kulit | masalah kulit | kandungan aktif]
        self.matrix_all = np.hstack([self.matrix[f] for f in FIELDS])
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

    def columns(self):
        """Daftar 42 kolom vektor gabungan: (no global, bagian, nama token)."""
        cols, n = [], 0
        for key, field in (("v", "type"), ("x", "concern"), ("z", "active")):
            for token in self.vocab[field]:
                n += 1
                cols.append((n, key, token.split("_", 1)[1]))
        return cols

    @staticmethod
    def norm_detail(vec, name):
        """Tulis ||vec|| = sqrt(e1^2 + e2^2 + ...) langkah demi langkah."""
        squares = " + ".join(f"{int(e)}^2" for e in vec)
        total = int(sum(e * e for e in vec))
        return (f"||{name}|| = sqrt({squares})\n"
                f"        = sqrt({total}) = {np.sqrt(total):.4f}")

    def trace_vectors(self, user_vectors):
        log("\n" + LINE)
        log("LANGKAH 3 - ONE-HOT ENCODING VEKTOR PENGGUNA (1 = dimiliki, 0 = tidak)")
        log(LINE)
        log("  Urutan kolom (dimensi) vektor DITETAPKAN SEKALI dan SAMA untuk semua")
        log("  produk dan pengguna, mengikuti urutan daftar di query_config.py:")
        log("    v (jenis kulit)     : urutan kunci SKIN_TYPE_SYNONYMS")
        log("    x (masalah kulit)   : urutan kunci SKIN_CONCERN_SYNONYMS")
        log("    z (kandungan aktif) : urutan USER_ACTIVE_OPTIONS (= pilihan di website)")
        log("  Urutan tidak mengubah hasil cosine, asalkan kolom ke-i pada produk dan")
        log("  pengguna mewakili atribut yang sama.")
        names = {"v": ("type", "jenis kulit"), "x": ("concern", "masalah kulit"),
                 "z": ("active", "kandungan aktif")}
        for key, (field, label) in names.items():
            vec = user_vectors[key]
            log(f"\n  Vektor {key} ({label}, {len(vec)} dimensi):")
            for i, (token, val) in enumerate(zip(self.vocab[field], vec), start=1):
                mark = "  <- dipilih pengguna" if val else ""
                log(f"    {key}[{i:>2}] {token.split('_', 1)[1]:<22} = {int(val)}{mark}")
            log(f"    {key} = [{', '.join(str(int(e)) for e in vec)}]")
            log("    Panjang vektor (norma) = akar dari jumlah kuadrat setiap elemen:")
            log("    " + self.norm_detail(vec, key))

    def trace_example(self, row_idx, user_vectors):
        """Contoh perhitungan cosine paling rinci untuk satu produk."""
        row = self.df.iloc[row_idx]
        a = self.matrix_all[row_idx]
        b = np.concatenate([user_vectors["v"], user_vectors["x"], user_vectors["z"]])
        log(f"\n  CONTOH PERHITUNGAN RINCI - produk: {row['Product_Name']} ({row['Product_Category']})")
        log(f"    Data produk: jenis kulit = {row['Skin_Type']}")
        log(f"                 masalah kulit = {row['Skin_Concern']}")
        log(f"                 kandungan aktif = {row['Active_Ingredients']}")
        log("    A = vektor produk, B = vektor pengguna (keduanya 42 kolom, urutan sama)")
        log(f"\n    {'No':>3} {'bagian':<6} {'atribut':<22} {'A_i':>3} {'B_i':>3} "
            f"{'A_i x B_i':>9} {'A_i^2':>6} {'B_i^2':>6}")
        for (n, key, name), ai, bi in zip(self.columns(), a, b):
            log(f"    {n:>3} {key:<6} {name:<22} {int(ai):>3} {int(bi):>3} "
                f"{int(ai * bi):>9} {int(ai * ai):>6} {int(bi * bi):>6}")
        dot, sa, sb = int(a @ b), int(a @ a), int(b @ b)
        log(f"    {'':>3} {'':<6} {'JUMLAH':<22} {'':>3} {'':>3} {dot:>9} {sa:>6} {sb:>6}")

        cols = self.columns()
        both = [cols[i][2] for i in range(len(a)) if a[i] and b[i]]
        log("\n    Langkah 1 - Dot product A.B = A_1xB_1 + A_2xB_2 + ... + A_42xB_42")
        log(f"      Kolom yang bernilai 1 di A DAN di B: {', '.join(both) if both else '(tidak ada)'}")
        log(f"      A.B = {' + '.join('1x1' for _ in both) or '0'}  (kolom lain 1x0, 0x1, 0x0 = 0)")
        log(f"          = {dot}")
        log("\n    Langkah 2 - Panjang vektor produk ||A|| = sqrt(A_1^2 + ... + A_42^2)")
        log(f"      Jumlah kolom bernilai 1 di A = {sa} (karena 1^2 = 1 dan 0^2 = 0)")
        log(f"      ||A|| = sqrt({' + '.join('1^2' for _ in range(sa)) or '0'}) = sqrt({sa}) = {np.sqrt(sa):.4f}")
        log("\n    Langkah 3 - Panjang vektor pengguna ||B|| = sqrt(B_1^2 + ... + B_42^2)")
        log(f"      Jumlah kolom bernilai 1 di B = {sb}")
        log(f"      ||B|| = sqrt({' + '.join('1^2' for _ in range(sb)) or '0'}) = sqrt({sb}) = {np.sqrt(sb):.4f}")
        na, nb = float(np.sqrt(sa)), float(np.sqrt(sb))
        cos = dot / (na * nb) if na * nb > 0 else 0.0
        log("\n    Langkah 4 - Cosine similarity")
        log("      cos(A,B) = A.B / (||A|| x ||B||)")
        log(f"               = {dot} / ({na:.4f} x {nb:.4f})")
        log(f"               = {dot} / {na * nb:.4f}")
        log(f"               = {cos:.4f}")

    def trace_all_products(self, scored):
        """Similarity input pengguna terhadap SELURUH produk (tanpa dipotong)."""
        if not TRACE:
            return
        width = max(20, int(scored["Product_Name"].astype(str).str.len().max()))
        log(f"\n  Hasil cosine similarity input pengguna terhadap SEMUA {self.N} produk:")
        for category in CATEGORIES:
            rows = scored[scored["Product_Category"].str.lower() == category.lower()]
            rows = rows.sort_values(by="similarity", ascending=False, kind="mergesort")
            log(f"\n  [{category}] {len(rows)} produk (urut dari skor terbesar)")
            log(f"    {'No':>4}  {'Produk':<{width}}  {'similarity':>10}  status")
            for i, (_, r) in enumerate(rows.iterrows(), start=1):
                status = "lolos" if r["type_match"] > 0 else "tidak lolos (jenis kulit tidak cocok)"
                log(f"    {i:>4}  {str(r['Product_Name']):<{width}}  "
                    f"{r['similarity']:>10.4f}  {status}")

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

        # Vektor gabungan pengguna: [v | x | z]
        user_vector = np.concatenate([user_vectors["v"], user_vectors["x"], user_vectors["z"]])

        scored = self.df.copy()
        scored["type_match"] = self.matrix["type"] @ user_vectors["v"]
        scored["similarity"] = self.cosine(self.matrix_all, user_vector)

        log("\n" + LINE)
        log(f"LANGKAH 4 - COSINE SIMILARITY ({self.N} produk, vektor gabungan {self.matrix_all.shape[1]} kolom)")
        log(LINE)
        total = self.matrix_all.shape[1]
        log("  Rumus: cos(A,B) = A.B / (||A|| x ||B||)")
        log("    A.B   = jumlah (A_i x B_i)       -> dot product")
        log("    ||A|| = sqrt(jumlah A_i^2)        -> panjang vektor produk")
        log("    ||B|| = sqrt(jumlah B_i^2)        -> panjang vektor pengguna")
        log("\n  Vektor gabungan: v, x, z DISAMBUNG menjadi satu vektor panjang")
        log(f"    B = [ v ({len(user_vectors['v'])} kolom) | x ({len(user_vectors['x'])} kolom)"
            f" | z ({len(user_vectors['z'])} kolom) ] = {total} kolom")
        log("    Hal yang sama dilakukan untuk setiap produk (vektor A).")
        log("    Jadi per produk cukup SATU nilai cosine (bukan 3 nilai terpisah),")
        log("    dan nilai itu yang dipakai untuk mengurutkan rekomendasi.")
        log(f"    B = [{', '.join(str(int(e)) for e in user_vector)}]")
        eligible = scored[scored["type_match"] > 0]
        best = int((eligible if len(eligible) else scored)["similarity"].idxmax())
        self.trace_example(best, user_vectors)
        self.trace_all_products(scored)

        log("\n" + LINE)
        log(f"LANGKAH 5 - FILTER JENIS KULIT, URUTKAN similarity, AMBIL TOP-{self.top_n} PER KATEGORI")
        log(LINE)
        log("  Kenapa ada filter jenis kulit?")
        log("    Jenis kulit adalah SYARAT WAJIB, bukan sekadar penambah skor.")
        log("    Pada vektor gabungan, jenis kulit hanya menyumbang sebagian kecil skor,")
        log("    sehingga produk yang TIDAK cocok jenis kulitnya tetap bisa mendapat skor")
        log("    tinggi hanya karena masalah kulit / kandungannya cocok. Contoh: produk")
        log("    khusus kulit kering bisa ikut terekomendasi untuk kulit berminyak.")
        log("    Maka produk wajib mencantumkan jenis kulit pengguna terlebih dahulu:")
        log("      type_match = A_v . B_v  (dot product bagian jenis kulit saja)")
        log("      type_match > 0  -> lolos, type_match = 0 -> tidak lolos")
        log("    Similarity tetap dihitung untuk SEMUA produk (lihat tabel langkah 4);")
        log("    filter hanya menentukan produk mana yang boleh masuk Top-N.")

        width = max(20, int(scored["Product_Name"].astype(str).str.len().max()))
        result = {}
        for category in CATEGORIES:
            in_cat = scored[scored["Product_Category"].str.lower() == category.lower()]
            candidates = in_cat[in_cat["type_match"] > 0].sort_values(
                by="similarity", ascending=False, kind="mergesort"
            )
            top = candidates.head(self.top_n)
            log(f"\n  [{category}] {len(in_cat)} produk -> {len(candidates)} lolos filter jenis kulit")
            log(f"    {'#':>2}  {'Produk':<{width}} {'similarity':>10}")
            for rank, (_, r) in enumerate(top.iterrows(), start=1):
                log(f"    {rank:>2}  {str(r['Product_Name']):<{width}} "
                    f"{r['similarity']:>10.4f}")
            result[category.lower()] = [
                self.format_product(row, rank)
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
    def format_product(row, rank):
        return {
            "rank": rank,
            "id": int(row["Id"]) if "Id" in row else None,
            "product_name": row["Product_Name"],
            "category": row["Product_Category"],
            "skin_type": row["Skin_Type"],
            "skin_concern": row["Skin_Concern"],
            "active_ingredients": row["Active_Ingredients"],
            "similarity": round(float(row["similarity"]), 4),
        }