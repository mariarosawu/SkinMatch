"""
Configuration file untuk Query Expansion.

Digunakan untuk memperkaya query user agar pencarian
berbasis TF-IDF lebih relevan dengan jenis dan
permasalahan kulit yang dipilih.

Query expansion bukan metode rekomendasi baru.
Metode rekomendasi tetap menggunakan Content-Based
Filtering dengan TF-IDF dan cosine similarity.
"""

# ============================================================
# Skin Type Synonyms (6 kategori)
# ============================================================

SKIN_TYPE_SYNONYMS = {
    "normal": [
        "normal",
        "normal skin",
        "balanced skin"
    ],

    "oily": [
        "oily",
        "oily skin",
        "excess sebum",
        "excess oil",
        "oil control"
    ],

    "dry": [
        "dry",
        "dry skin",
        "rough skin",
        "flaky skin",
        "tight skin"
    ],

    "combination": [
        "combination",
        "combination skin",
        "mixed skin",
        "oily t-zone",
        "dry cheeks"
    ],

    "sensitive": [
        "sensitive",
        "sensitive skin",
        "easily irritated skin",
        "reactive skin"
    ],

    "acne-prone": [
        "acne-prone",
        "acne prone",
        "acne-prone skin",
        "breakout-prone skin",
        "blemish-prone skin"
    ]
}


# ============================================================
# Skin Concern Synonyms (20 kategori)
# ============================================================

SKIN_CONCERN_SYNONYMS = {
    "acne": [
        "acne",
        "pimple",
        "pimples",
        "breakout",
        "breakouts",
        "blemish",
        "blemishes"
    ],

    "clogged pores": [
        "clogged pores",
        "blocked pores",
        "congested pores",
        "pore congestion"
    ],

    "blackheads": [
        "blackheads",
        "blackhead",
        "open comedones",
        "open comedone"
    ],

    "whiteheads": [
        "whiteheads",
        "whitehead",
        "closed comedones",
        "closed comedone"
    ],

    "excess oil": [
        "excess oil",
        "excess sebum",
        "oily skin",
        "excessive oil production",
        "oiliness"
    ],

    "irritation-prone skin": [
        "irritation-prone skin",
        "irritation prone skin",
        "easily irritated skin",
        "irritation-prone",
        "skin prone to irritation"
    ],

    "dehydrated skin": [
        "dehydrated skin",
        "skin dehydration",
        "dehydration",
        "lack of water",
        "water deficiency in skin"
    ],

    "sensitive skin": [
        "sensitive skin",
        "skin sensitivity",
        "reactive skin",
        "easily irritated skin"
    ],

    "damaged skin barrier": [
        "damaged skin barrier",
        "skin barrier damage",
        "impaired skin barrier",
        "weak skin barrier",
        "barrier repair"
    ],

    "mild acne": [
        "mild acne",
        "mild pimples",
        "small pimples",
        "mild breakouts",
        "comedonal acne"
    ],

    "dull skin": [
        "dull skin",
        "dull complexion",
        "lack of radiance",
        "lack of glow",
        "lackluster skin"
    ],

    "redness/irritation": [
        "redness",
        "skin redness",
        "red skin",
        "skin irritation",
        "redness and irritation"
    ],

    "uneven skin tone": [
        "uneven skin tone",
        "uneven complexion",
        "uneven skin color",
        "uneven pigmentation"
    ],

    "hyperpigmentation": [
        "hyperpigmentation",
        "excess pigmentation",
        "dark pigmentation",
        "excess melanin"
    ],

    "acne marks": [
        "acne marks",
        "post-acne marks",
        "post acne marks",
        "acne blemish marks",
        "post-inflammatory marks"
    ],

    "inflamed acne": [
        "inflamed acne",
        "inflammatory acne",
        "inflamed pimples",
        "red inflamed pimples",
        "painful acne"
    ],

    "early aging": [
        "early aging",
        "premature aging",
        "premature skin aging",
        "signs of aging",
        "anti-aging"
    ],

    "fine lines": [
        "fine lines",
        "early fine lines",
        "facial lines",
        "small wrinkles"
    ],

    "dark spots": [
        "dark spots",
        "dark spot",
        "dark marks",
        "skin spots",
        "sun spots"
    ],

    "uv exposure": [
        "uv exposure",
        "ultraviolet exposure",
        "sun exposure",
        "uv radiation",
        "sun damage"
    ]
}


# ============================================================
# Active Ingredients
# Kata kunci pendukung berdasarkan skin concern
# ============================================================

ACTIVE_INGREDIENTS = {
    "acne": [
        "salicylic acid",
        "benzoyl peroxide",
        "sulfur",
        "tea tree",
        "niacinamide"
    ],

    "clogged pores": [
        "salicylic acid",
        "bha",
        "glycolic acid",
        "lactic acid"
    ],

    "blackheads": [
        "salicylic acid",
        "bha",
        "glycolic acid"
    ],

    "whiteheads": [
        "salicylic acid",
        "bha",
        "retinol"
    ],

    "excess oil": [
        "niacinamide",
        "salicylic acid",
        "zinc",
        "zinc pca"
    ],

    "irritation-prone skin": [
        "panthenol",
        "allantoin",
        "centella asiatica",
        "madecassoside"
    ],

    "dehydrated skin": [
        "hyaluronic acid",
        "glycerin",
        "betaine",
        "panthenol",
        "sodium hyaluronate"
    ],

    "sensitive skin": [
        "panthenol",
        "allantoin",
        "centella asiatica",
        "madecassoside",
        "ceramide"
    ],

    "damaged skin barrier": [
        "ceramide",
        "panthenol",
        "cholesterol",
        "squalane",
        "fatty acids"
    ],

    "mild acne": [
        "salicylic acid",
        "niacinamide",
        "sulfur",
        "azelaic acid"
    ],

    "dull skin": [
        "vitamin c",
        "niacinamide",
        "glycolic acid",
        "lactic acid"
    ],

    "redness/irritation": [
        "centella asiatica",
        "allantoin",
        "panthenol",
        "madecassoside"
    ],

    "uneven skin tone": [
        "niacinamide",
        "vitamin c",
        "alpha arbutin",
        "tranexamic acid"
    ],

    "hyperpigmentation": [
        "niacinamide",
        "alpha arbutin",
        "tranexamic acid",
        "kojic acid",
        "vitamin c"
    ],

    "acne marks": [
        "niacinamide",
        "azelaic acid",
        "alpha arbutin",
        "tranexamic acid",
        "vitamin c"
    ],

    "inflamed acne": [
        "benzoyl peroxide",
        "salicylic acid",
        "azelaic acid",
        "niacinamide"
    ],

    "early aging": [
        "retinol",
        "retinal",
        "peptide",
        "bakuchiol",
        "adenosine"
    ],

    "fine lines": [
        "retinol",
        "retinal",
        "peptide",
        "hyaluronic acid",
        "adenosine"
    ],

    "dark spots": [
        "niacinamide",
        "alpha arbutin",
        "tranexamic acid",
        "kojic acid",
        "vitamin c"
    ],

    "uv exposure": [
        "zinc oxide",
        "titanium dioxide",
        "avobenzone",
        "octocrylene",
        "octinoxate"
    ]
}