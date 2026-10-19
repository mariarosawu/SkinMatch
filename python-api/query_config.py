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

    "irritation skin": [
        "irritation skin",
        "irritation",
        "easily irritated skin",
        "irritation-prone",
        "skin prone to irritation"
    ],

    "dehydrated skin": [
        "dehydrated skin",
        "dehydrated",
        "skin dehydration",
        "dehydration",
        "lack of water",
        "water deficiency in skin"
    ],

    "sensitive skin": [
        "sensitive skin",
        "sensitive",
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

    "redness": [
        "redness",
        "skin redness",
        "red skin",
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
# Ingredient keywords and INCI synonyms mapped to skin concerns
#
# Purpose:
# - Expand ingredient matching for content-based recommendations.
# - Recognize common ingredient names and INCI variations.
# - Support TF-IDF query expansion and ingredient-based filtering.
#
# Important:
# - These keywords indicate potential ingredient relevance,
#   not guaranteed product efficacy.
# - Ingredient concentration, formulation, product type, and
#   contact time may affect the actual benefits.
# ============================================================

ACTIVE_INGREDIENTS = {
    # --------------------------------------------------------
    # ACNE AND CLOGGED PORES
    # --------------------------------------------------------

    "acne": [
        "salicylic acid",
        "beta hydroxy acid",
        "bha",
        "capryloyl salicylic acid",
        "lipo hydroxy acid",
        "benzoyl peroxide",
        "sulfur",
        "tea tree",
        "melaleuca alternifolia leaf oil",
        "niacinamide",
        "azelaic acid",
        "zinc pca",
        "zinc gluconate",
        "zinc oxide",
        "retinol",
        "adapalene"
    ],

    "clogged pores": [
        "salicylic acid",
        "bha",
        "beta hydroxy acid",
        "capryloyl salicylic acid",
        "lipo hydroxy acid",
        "glycolic acid",
        "lactic acid",
        "mandelic acid",
        "gluconolactone",
        "lactobionic acid",
        "retinol",
        "retinal",
        "niacinamide"
    ],

    "blackheads": [
        "salicylic acid",
        "bha",
        "beta hydroxy acid",
        "capryloyl salicylic acid",
        "glycolic acid",
        "mandelic acid",
        "lactic acid",
        "retinol",
        "retinal",
        "niacinamide"
    ],

    "whiteheads": [
        "salicylic acid",
        "bha",
        "capryloyl salicylic acid",
        "glycolic acid",
        "mandelic acid",
        "lactic acid",
        "retinol",
        "retinal",
        "azelaic acid"
    ],

    "excess oil": [
        "niacinamide",
        "salicylic acid",
        "bha",
        "zinc",
        "zinc pca",
        "zinc gluconate",
        "sulfur",
        "clay",
        "kaolin",
        "bentonite",
        "silica",
        "carnitine",
        "green tea",
        "camellia sinensis leaf extract",
        "witch hazel",
        "hamamelis virginiana"
    ],

    "mild acne": [
        "salicylic acid",
        "bha",
        "niacinamide",
        "sulfur",
        "azelaic acid",
        "zinc pca",
        "zinc gluconate",
        "tea tree",
        "melaleuca alternifolia leaf oil",
        "green tea",
        "camellia sinensis leaf extract"
    ],

    "inflamed acne": [
        "benzoyl peroxide",
        "salicylic acid",
        "azelaic acid",
        "niacinamide",
        "sulfur",
        "zinc gluconate",
        "centella asiatica",
        "madecassoside",
        "panthenol",
        "allantoin",
        "bisabolol",
        "dipotassium glycyrrhizate"
    ],

    # --------------------------------------------------------
    # HYDRATION AND SKIN BARRIER
    # --------------------------------------------------------

    "dehydrated skin": [
        "hyaluronic acid",
        "sodium hyaluronate",
        "hydrolyzed hyaluronic acid",
        "sodium acetylated hyaluronate",
        "hydrolyzed sodium hyaluronate",
        "glycerin",
        "glycerol",
        "butylene glycol",
        "propylene glycol",
        "propanediol",
        "pentylene glycol",
        "betaine",
        "panthenol",
        "dexpanthenol",
        "sodium pca",
        "pca",
        "sodium lactate",
        "trehalose",
        "saccharide isomerate",
        "beta glucan",
        "biosaccharide gum-1",
        "urea",
        "hydroxyethyl urea",
        "polyglutamic acid",
        "amino acids",
        "hydrolyzed collagen",
        "collagen"
    ],

    "sensitive skin": [
        "panthenol",
        "allantoin",
        "centella asiatica",
        "madecassoside",
        "asiaticoside",
        "asiatic acid",
        "madecassic acid",
        "ceramide",
        "ceramide np",
        "ceramide ap",
        "ceramide eop",
        "beta glucan",
        "bisabolol",
        "colloidal oatmeal",
        "avena sativa kernel flour",
        "dipotassium glycyrrhizate",
        "glycyrrhetinic acid",
        "aloe vera",
        "aloe barbadensis leaf juice",
        "ectoin",
        "squalane",
        "hydrogenated lecithin"
    ],

    "irritation skin": [
        "panthenol",
        "allantoin",
        "centella asiatica",
        "madecassoside",
        "asiaticoside",
        "bisabolol",
        "beta glucan",
        "colloidal oatmeal",
        "avena sativa kernel flour",
        "dipotassium glycyrrhizate",
        "glycyrrhetinic acid",
        "aloe vera",
        "aloe barbadensis leaf juice",
        "ectoin",
        "licorice extract",
        "glycyrrhiza glabra root extract",
        "glycyrrhiza inflata root extract",
        "chamomile",
        "chamomilla recutita flower extract",
        "madecassic acid"
    ],

    "damaged skin barrier": [
        "ceramide",
        "ceramide np",
        "ceramide ap",
        "ceramide eop",
        "ceramide ns",
        "ceramide as",
        "cholesterol",
        "phytosphingosine",
        "fatty acids",
        "linoleic acid",
        "linolenic acid",
        "stearic acid",
        "palmitic acid",
        "squalane",
        "squalene",
        "panthenol",
        "glycerin",
        "petrolatum",
        "paraffinum liquidum",
        "mineral oil",
        "dimethicone",
        "shea butter",
        "butyrospermum parkii butter",
        "colloidal oatmeal",
        "beta glucan",
        "hydrogenated lecithin",
        "niacinamide",
        "urea",
        "ectoin"
    ],

    # --------------------------------------------------------
    # DULLNESS AND UNEVEN SKIN TONE
    # --------------------------------------------------------

    "dull skin": [
        "vitamin c",
        "ascorbic acid",
        "ascorbyl glucoside",
        "sodium ascorbyl phosphate",
        "magnesium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid",
        "ascorbyl tetraisopalmitate",
        "niacinamide",
        "glycolic acid",
        "lactic acid",
        "mandelic acid",
        "gluconolactone",
        "lactobionic acid",
        "ferulic acid",
        "tocopherol",
        "tocopheryl acetate",
        "licorice extract",
        "alpha arbutin"
    ],

    "uneven skin tone": [
        "niacinamide",
        "vitamin c",
        "ascorbic acid",
        "ascorbyl glucoside",
        "sodium ascorbyl phosphate",
        "magnesium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid",
        "ascorbyl tetraisopalmitate",
        "alpha arbutin",
        "arbutin",
        "tranexamic acid",
        "kojic acid",
        "azelaic acid",
        "licorice extract",
        "glycyrrhiza glabra root extract",
        "glycyrrhiza inflata root extract",
        "glabridin",
        "4-butylresorcinol",
        "resorcinol",
        "thiamidol",
        "diglucosyl gallic acid",
        "glycolic acid",
        "lactic acid"
    ],

    "hyperpigmentation": [
        "niacinamide",
        "alpha arbutin",
        "arbutin",
        "tranexamic acid",
        "kojic acid",
        "vitamin c",
        "ascorbic acid",
        "ascorbyl glucoside",
        "sodium ascorbyl phosphate",
        "magnesium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid",
        "ascorbyl tetraisopalmitate",
        "azelaic acid",
        "4-butylresorcinol",
        "thiamidol",
        "glabridin",
        "licorice extract",
        "diglucosyl gallic acid",
        "glycolic acid",
        "lactic acid",
        "retinol",
        "retinal"
    ],

    "acne marks": [
        "niacinamide",
        "azelaic acid",
        "alpha arbutin",
        "tranexamic acid",
        "kojic acid",
        "vitamin c",
        "ascorbic acid",
        "ascorbyl glucoside",
        "sodium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid",
        "retinol",
        "retinal",
        "glycolic acid",
        "lactic acid",
        "mandelic acid",
        "licorice extract",
        "4-butylresorcinol"
    ],

    "dark spots": [
        "niacinamide",
        "alpha arbutin",
        "arbutin",
        "tranexamic acid",
        "kojic acid",
        "vitamin c",
        "ascorbic acid",
        "ascorbyl glucoside",
        "sodium ascorbyl phosphate",
        "magnesium ascorbyl phosphate",
        "3-o-ethyl ascorbic acid",
        "ascorbyl tetraisopalmitate",
        "azelaic acid",
        "4-butylresorcinol",
        "thiamidol",
        "glabridin",
        "licorice extract",
        "diglucosyl gallic acid",
        "retinol",
        "retinal"
    ],

    # --------------------------------------------------------
    # REDNESS AND SKIN COMFORT
    # --------------------------------------------------------

    "redness": [
        "centella asiatica",
        "madecassoside",
        "asiaticoside",
        "asiatic acid",
        "madecassic acid",
        "allantoin",
        "panthenol",
        "bisabolol",
        "beta glucan",
        "colloidal oatmeal",
        "avena sativa kernel flour",
        "dipotassium glycyrrhizate",
        "glycyrrhetinic acid",
        "aloe vera",
        "ectoin",
        "chamomile",
        "green tea",
        "camellia sinensis leaf extract"
    ],

    # --------------------------------------------------------
    # EARLY AGING AND FINE LINES
    # --------------------------------------------------------

    "early aging": [
        "retinol",
        "retinal",
        "retinyl palmitate",
        "retinyl propionate",
        "bakuchiol",
        "peptide",
        "palmitoyl tripeptide-1",
        "palmitoyl tetrapeptide-7",
        "palmitoyl pentapeptide-4",
        "copper tripeptide-1",
        "acetyl hexapeptide-8",
        "adenosine",
        "vitamin c",
        "ascorbic acid",
        "tocopherol",
        "tocopheryl acetate",
        "coenzyme q10",
        "ubiquinone",
        "ferulic acid",
        "niacinamide",
        "hyaluronic acid",
        "sodium hyaluronate",
        "sunscreen",
        "zinc oxide",
        "titanium dioxide",
        "avobenzone"
    ],

    "fine lines": [
        "retinol",
        "retinal",
        "retinyl palmitate",
        "retinyl propionate",
        "bakuchiol",
        "peptide",
        "palmitoyl tripeptide-1",
        "palmitoyl tetrapeptide-7",
        "palmitoyl pentapeptide-4",
        "copper tripeptide-1",
        "acetyl hexapeptide-8",
        "adenosine",
        "hyaluronic acid",
        "sodium hyaluronate",
        "hydrolyzed hyaluronic acid",
        "glycerin",
        "polyglutamic acid",
        "collagen",
        "hydrolyzed collagen",
        "niacinamide",
        "vitamin c",
        "ascorbic acid",
        "tocopherol",
        "bakuchiol"
    ],

    # --------------------------------------------------------
    # UV PROTECTION
    # --------------------------------------------------------

    "uv exposure": [
        # Mineral UV filters
        "zinc oxide",
        "titanium dioxide",

        # UVA filters
        "avobenzone",
        "butyl methoxydibenzoylmethane",
        "diethylamino hydroxybenzoyl hexyl benzoate",
        "dihydroxybenzophenone",
        "ecamsule",

        # Broad-spectrum filters
        "bis-ethylhexyloxyphenol methoxyphenyl triazine",
        "bemotrizinol",
        "methylene bis-benzotriazolyl tetramethylbutylphenol",
        "bisoctrizole",

        # Primarily UVB filters
        "octocrylene",
        "octinoxate",
        "ethylhexyl methoxycinnamate",
        "homosalate",
        "octisalate",
        "ethylhexyl salicylate",
        "octyl salicylate",
        "ethylhexyl triazone",
        "phenylbenzimidazole sulfonic acid",
        "ensulizole",
        "isoamyl p-methoxycinnamate",
        "amiloxate",
        "polysilicone-15",

        # Supporting antioxidants
        "tocopherol",
        "tocopheryl acetate",
        "vitamin c",
        "ascorbic acid",
        "ferulic acid",
        "green tea",
        "camellia sinensis leaf extract"
    ]
}