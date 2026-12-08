"""
Configuration file untuk Query Expansion dan Normalisasi Token.

Digunakan oleh preprocessing.py dan recommendation.py agar:
- nilai skin type, skin concern, dan active ingredients di database
  dan di input user dipetakan ke token kanonik yang SAMA;
- kandungan aktif pilihan user dicocokkan dengan kandungan aktif produk.

Metode rekomendasi: Content-Based Filtering dengan One-Hot Encoding
dan cosine similarity per atribut.

Catatan penting:
- ACTIVE_INGREDIENTS TIDAK dipakai untuk menambah query (tidak ada
  urutan prioritas). Daftar ini hanya menjadi kamus kandungan aktif yang
  dikenali dan bahan pemetaan halaman Get to Know.
- Keyword ingredient hanya menandakan potensi relevansi,
  bukan jaminan efektivitas produk.
- Nilai "all skin types" dan "all skin concerns" di database TIDAK
  didaftarkan di sini. Keduanya ditangani di preprocessing.py:
  "all skin types"    -> diekspansi ke ALL_SKIN_TYPES
  "all skin concerns" -> diekspansi ke seluruh key SKIN_CONCERN_SYNONYMS
                         (klausa "except ..." dikecualikan)
"""

# ============================================================
# Skin Types (6 kategori)
# Key dipakai sebagai token kanonik (type_oily, type_acne_prone, ...)
# Synonym ikut dipetakan ke key oleh preprocessing.py.
# ============================================================

SKIN_TYPE_SYNONYMS = {
    "normal": ["normal", "normal skin", "balanced skin"],
    "oily": ["oily", "oily skin", "excess sebum", "excess oil", "oil control"],
    "dry": ["dry", "dry skin", "rough skin", "flaky skin", "tight skin"],
    "combination": [
        "combination", "combination skin", "mixed skin",
        "oily t-zone", "dry cheeks"
    ],
    "sensitive": [
        "sensitive", "sensitive skin",
        "easily irritated skin", "reactive skin"
    ],
    "acne-prone": [
        "acne-prone", "acne prone", "acne-prone skin",
        "breakout-prone skin", "blemish-prone skin"
    ],
}

# Produk bertuliskan "all skin types" dianggap cocok untuk tipe-tipe ini.
ALL_SKIN_TYPES = ["normal", "oily", "dry", "combination", "acne-prone", "sensitive"]


# ============================================================
# Skin Concern Synonyms (20 kategori)
# Dipakai untuk menormalkan teks skin_concern di database
# ke key kanonik. Satu synonym hanya boleh muncul di SATU concern
# (hindari duplikasi supaya pemetaan tidak ambigu).
# ============================================================

SKIN_CONCERN_SYNONYMS = {
    "acne": [
        "acne", "pimple", "pimples", "breakout", "breakouts",
        "blemish", "blemishes"
    ],
    "clogged pores": [
        "clogged pores", "blocked pores", "congested pores",
        "pore congestion"
    ],
    "blackheads": [
        "blackheads", "blackhead", "open comedones", "open comedone"
    ],
    "whiteheads": [
        "whiteheads", "whitehead", "closed comedones", "closed comedone",
        "white heads"
    ],
    "excess oil": [
        "excess oil", "excess sebum", "oily skin",
        "excessive oil production", "oiliness"
    ],
    "irritation skin": [
        "irritation skin", "irritation", "easily irritated skin",
        "irritation-prone", "skin prone to irritation"
    ],
    "dehydrated skin": [
        "dehydrated skin", "dehydrated", "skin dehydration",
        "dehydration", "lack of water", "water deficiency in skin"
    ],
    "sensitive skin": [
        "sensitive skin", "sensitive", "skin sensitivity", "reactive skin"
    ],
    "damaged skin barrier": [
        "damaged skin barrier", "skin barrier damage",
        "impaired skin barrier", "weak skin barrier", "barrier repair",
        "skin barrier", "skin barrier support", "barrier"
    ],
    "mild acne": [
        "mild acne", "mild pimples", "small pimples",
        "mild breakouts", "comedonal acne"
    ],
    "dull skin": [
        "dull skin", "dull complexion", "lack of radiance",
        "lack of glow", "lackluster skin", "dullness"
    ],
    "redness": ["redness", "skin redness", "red skin"],
    "uneven skin tone": [
        "uneven skin tone", "uneven complexion",
        "uneven skin color", "uneven pigmentation",
        "uneven skin"
    ],
    "hyperpigmentation": [
        "hyperpigmentation", "excess pigmentation",
        "dark pigmentation", "excess melanin"
    ],
    "acne marks": [
        "acne marks", "post-acne marks", "post acne marks",
        "acne blemish marks", "post-inflammatory marks"
    ],
    "inflamed acne": [
        "inflamed acne", "inflammatory acne", "inflamed pimples",
        "red inflamed pimples", "painful acne",
        "inflammed acne"
    ],
    "early aging": [
        "early aging", "premature aging", "premature skin aging",
        "signs of aging", "anti-aging"
    ],
    "fine lines": [
        "fine lines", "early fine lines", "facial lines", "small wrinkles"
    ],
    "dark spots": [
        "dark spots", "dark spot", "dark marks", "skin spots", "sun spots"
    ],
    "uv exposure": [
        "uv exposure", "ultraviolet exposure", "sun exposure",
        "uv radiation", "sun damage"
    ],
}

# Ingredients umum yang tidak dihitung sebagai active ingredients.
# Hanya digunakan untuk membersihkan kolom active_ingredients.
IGNORED_ACTIVE_INGREDIENTS = {
    "water",
    "aqua",
    "fragrance",
    "parfum",
    "perfume",
    "colorant",
    "colorants",
    "ci 19140",
    "ci 42090",
    # surfaktan yang namanya mengandung kata kandungan aktif
    "cocamidopropyl betaine",
    "sodium cocoyl apple amino acids",
}

# ============================================================
# Active Ingredient Aliases
# Nama kanonik -> alias / nama INCI / nama lain.
#
# Hanya memuat kandungan aktif yang benar-benar terdapat pada
# data produk. Kamus ini dipakai untuk mengenali kandungan aktif; vektor
# one-hot hanya memakai 16 kandungan di USER_ACTIVE_OPTIONS.
# Tujuan: "BHA", "Salicylic Acid", dan "Capryloyl Salicylic Acid"
# menjadi SATU token (active_salicylic_acid) di dokumen maupun query.
#
# Hindari alias yang terlalu pendek/umum (misalnya "pca", "acid")
# karena bisa salah memetakan.
# ============================================================

ACTIVE_ALIASES = {
    "tea tree": [
        "melaleuca alternifolia leaf oil", "melaleuca alternifolia",
        "tea tree oil", "tea tree leaf oil"
    ],
    "bisoctrizole": [
        "methylene bis-benzotriazolyl tetramethylbutylphenol", "tinosorb m"
    ],
    "salicylic acid": [
        "bha", "beta hydroxy acid", "capryloyl salicylic acid",
        "lipo hydroxy acid", "betaine salicylate"
    ],
    "niacinamide": [
        "vitamin b3", "nicotinamide"
    ],
    "vitamin c": [
        "ascorbic acid", "l-ascorbic acid", "ascorbyl glucoside",
        "sodium ascorbyl phosphate", "magnesium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid", "ethyl ascorbic acid",
        "ascorbyl tetraisopalmitate"
    ],
    "hyaluronic acid": [
        "sodium hyaluronate", "hydrolyzed hyaluronic acid",
        "sodium acetylated hyaluronate", "hydrolyzed sodium hyaluronate",
        "hyaluronic"
    ],
    "green tea": [
        "camellia sinensis leaf extract", "green tea extract"
    ],
    "licorice extract": [
        "glycyrrhiza glabra root extract", "glycyrrhiza inflata root extract",
        "licorice root extract"
    ],
    "alpha arbutin": [
        "arbutin"
    ],
    "centella asiatica": [
        "madecassoside", "asiaticoside", "asiatic acid", "madecassic acid",
        "cica"
    ],
    "ceramide": [
        "ceramides", "ceramide np", "ceramide ap", "ceramide eop",
        "ceramide ns", "ceramide as"
    ],
    "aloe vera": [
        "aloe barbadensis leaf juice", "aloe barbadensis leaf extract"
    ],
    "chamomile": [
        "chamomilla recutita flower extract"
    ],
    "panthenol": [
        "dexpanthenol", "vitamin b5"
    ],
    "glycerin": [
        "glycerol"
    ],
    "shea butter": [
        "butyrospermum parkii butter"
    ],
    "tocopherol": [
        "tocopheryl acetate", "vitamin e"
    ],
    "avobenzone": [
        "butyl methoxydibenzoylmethane"
    ],
    "octinoxate": [
        "ethylhexyl methoxycinnamate", "octyl methoxycinnamate"
    ],
    "betaine": [
        "trimethylglycine"
    ],
    "sodium lactate": [],
    "pca": [
        "pyrrolidone carboxylic acid"
    ],
    "creatine": [],
    "arginine": [
        "l-arginine"
    ],
    "carnitine": [
        "l-carnitine"
    ],
    "glycyrrhetinic acid": [],
    "dipotassium glycyrrhizate": [
        "dipotassium glycyrrhizinate"
    ],
    "octocrylene": [],
    "homosalate": [],
    "ethylhexyl salicylate": [
        "octisalate", "octyl salicylate"
    ],
    "bis-ethylhexyloxyphenol methoxyphenyl triazine": [
        "bemotrizinol", "tinosorb s"
    ],
    "evening primrose oil": [
        "oenothera biennis oil"
    ],
    "rosehip oil": [
        "rosa canina fruit oil"
    ],
    "argan oil": [
        "argania spinosa kernel oil"
    ],
    "chamomile extract": [
        "chamomilla recutita flower extract"
    ],
    "lavender extract": [
        "lavandula angustifolia extract"
    ],
    "peppermint extract": [
        "mentha piperita leaf extract"
    ],
    "rosemary extract": [
        "rosmarinus officinalis leaf extract"
    ],
    "freesia extract": [
        "freesia refracta extract"
    ],
    "monarda extract": [
        "monarda didyma leaf extract"
    ],
}


# ============================================================
# Active Ingredients per Skin Concern
# Hanya memuat kandungan aktif yang terdapat pada data produk.
# Urutan penulisan TIDAK berpengaruh pada perhitungan.
# ============================================================

ACTIVE_INGREDIENTS = {
    # ---------------- ACNE AND CLOGGED PORES ----------------
    "acne": [
        "salicylic acid", "niacinamide", "sulfur", "zinc pca",
        "zinc gluconate", "zinc oxide", "retinol", "carnitine", "green tea",
        "glycyrrhetinic acid", "licorice extract"
    ],
    "clogged pores": [
        "salicylic acid", "niacinamide", "glycolic acid", "lactic acid",
        "retinol"
    ],
    "blackheads": [
        "salicylic acid", "niacinamide", "glycolic acid", "lactic acid",
        "retinol"
    ],
    "whiteheads": [
        "salicylic acid", "glycolic acid", "lactic acid", "retinol"
    ],
    "excess oil": [
        "niacinamide", "salicylic acid", "zinc pca", "zinc gluconate",
        "sulfur", "carnitine", "green tea"
    ],
    "mild acne": [
        "salicylic acid", "niacinamide", "sulfur", "zinc pca",
        "zinc gluconate", "green tea"
    ],
    "inflamed acne": [
        "salicylic acid", "niacinamide", "sulfur", "zinc gluconate",
        "centella asiatica", "panthenol", "allantoin", "bisabolol",
        "dipotassium glycyrrhizate"
    ],

    # ---------------- HYDRATION AND SKIN BARRIER ----------------
    "dehydrated skin": [
        "hyaluronic acid", "glycerin", "panthenol", "betaine", "beta glucan", "urea", "butylene glycol", "propanediol",
        "propylene glycol", "sodium lactate", "saccharide isomerate",
        "pca", "creatine", "arginine", "collagen",
        "biosaccharide gum-1"
    ],
    "sensitive skin": [
        "centella asiatica", "panthenol", "allantoin", "ceramide",
        "beta glucan", "bisabolol", "aloe vera", "dipotassium glycyrrhizate",
        "glycyrrhetinic acid"
    ],
    "irritation skin": [
        "centella asiatica", "panthenol", "allantoin", "bisabolol",
        "beta glucan", "aloe vera", "licorice extract", "chamomile",
        "dipotassium glycyrrhizate", "glycyrrhetinic acid"
    ],
    "damaged skin barrier": [
        "ceramide", "panthenol", "glycerin", "niacinamide", "urea",
        "shea butter", "beta glucan"
    ],

    # ---------------- DULLNESS AND UNEVEN SKIN TONE ----------------
    "dull skin": [
        "vitamin c", "niacinamide", "glycolic acid", "lactic acid",
        "tocopherol", "licorice extract", "alpha arbutin"
    ],
    "uneven skin tone": [
        "niacinamide", "vitamin c", "alpha arbutin", "tranexamic acid",
        "licorice extract", "4-butylresorcinol", "diglucosyl gallic acid",
        "glycolic acid", "lactic acid"
    ],
    "hyperpigmentation": [
        "niacinamide", "alpha arbutin", "tranexamic acid", "vitamin c",
        "4-butylresorcinol", "licorice extract", "diglucosyl gallic acid",
        "glycolic acid", "lactic acid", "retinol"
    ],
    "acne marks": [
        "niacinamide", "alpha arbutin", "tranexamic acid", "vitamin c",
        "retinol", "glycolic acid", "lactic acid", "licorice extract",
        "4-butylresorcinol"
    ],
    "dark spots": [
        "niacinamide", "alpha arbutin", "tranexamic acid", "vitamin c",
        "4-butylresorcinol", "licorice extract", "diglucosyl gallic acid",
        "retinol"
    ],

    # ---------------- REDNESS AND SKIN COMFORT ----------------
    "redness": [
        "centella asiatica", "panthenol", "allantoin", "bisabolol",
        "beta glucan", "aloe vera", "chamomile", "green tea",
        "dipotassium glycyrrhizate", "glycyrrhetinic acid",
        "licorice extract", "chamomile extract",
        "lavender extract", "peppermint extract", "rosemary extract",
        "freesia extract", "monarda extract"
    ],

    # ---------------- EARLY AGING AND FINE LINES ----------------
    "early aging": [
        "retinol", "bakuchiol", "niacinamide", "vitamin c", "hyaluronic acid",
        "tocopherol", "zinc oxide", "titanium dioxide", "avobenzone"
    ],
    "fine lines": [
        "retinol", "bakuchiol", "hyaluronic acid", "niacinamide", "vitamin c",
        "glycerin", "collagen", "tocopherol"
    ],

    # ---------------- UV PROTECTION ----------------
    "uv exposure": [
        "zinc oxide", "titanium dioxide", "avobenzone",
        "diethylamino hydroxybenzoyl hexyl benzoate", "octocrylene",
        "octinoxate", "homosalate", "ethylhexyl triazone",
        "phenylbenzimidazole sulfonic acid", "isoamyl p-methoxycinnamate",
        "tocopherol", "vitamin c", "green tea", "ethylhexyl salicylate",
        "bis-ethylhexyloxyphenol methoxyphenyl triazine"
    ],
}


# ============================================================
# Pilihan kandungan aktif yang ditampilkan di form website.
# Hanya kandungan yang ada di ketiga kategori produk.
# Key = nama kanonik (harus ada di kamus), value = label tampilan.
# ============================================================

USER_ACTIVE_OPTIONS = {
    "niacinamide": "Niacinamide",
    "centella asiatica": "Centella Asiatica",
    "allantoin": "Allantoin",
    "hyaluronic acid": "Hyaluronic Acid",
    "panthenol": "Panthenol (Vitamin B5)",
    "ceramide": "Ceramide",
    "salicylic acid": "Salicylic Acid (BHA)",
    "vitamin c": "Vitamin C",
    "tranexamic acid": "Tranexamic Acid",
    "lactic acid": "Lactic Acid (AHA)",
    "tocopherol": "Vitamin E (Tocopherol)",
    "zinc pca": "Zinc PCA",
    "glycolic acid": "Glycolic Acid (AHA)",
    "urea": "Urea",
    "alpha arbutin": "Alpha Arbutin",
    "aloe vera": "Aloe Vera",
}

# Jumlah produk yang direkomendasikan per kategori.
# Diperbarui setelah hasil survei (persentil 75 jumlah produk cocok, maks 5).
TOP_N = 3