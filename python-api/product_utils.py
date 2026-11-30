"""
Utility for formatting product recommendation results.

Used to:
1. Identify active ingredients from the Ingredients column.
2. Display identified active ingredients.
3. Generate recommendation reasons based on
   identified ingredients.

This utility does not modify the Content-Based Filtering method.
Recommendations use One-Hot Encoding and cosine similarity.
"""

import re


# ==========================================================
# Active Ingredients Dictionary
# Ingredient descriptions for SkinMatch recommendation results
#
# Purpose:
# - Explain the general skincare function of recognized ingredients.
# - Support ingredient information displayed on result pages.
# - Recognize common INCI names and ingredient synonyms.
#
# Notes:
# - Ingredient presence does not guarantee product efficacy.
# - Actual benefits depend on concentration and formulation.
# - UV filters should not be confused with acne or brightening
#   treatment ingredients.
# ==========================================================

ACTIVE_INFO = {
    # ------------------------------------------------------
    # ACNE AND PORE CARE
    # ------------------------------------------------------

    "salicylic acid":
        "Salicylic Acid is a beta hydroxy acid (BHA) that helps "
        "exfoliate the skin and clear material from pores.",

    "beta hydroxy acid":
        "Beta Hydroxy Acids help exfoliate the skin. Their effects "
        "depend on the specific acid and product formulation.",

    "bha":
        "BHA refers to beta hydroxy acids, commonly used to exfoliate "
        "the skin and help address clogged pores.",

    "capryloyl salicylic acid":
        "Capryloyl Salicylic Acid, also known as Lipo Hydroxy Acid, "
        "is used as an exfoliating ingredient in skincare products.",

    "lipo hydroxy acid":
        "Lipo Hydroxy Acid is an exfoliating ingredient related to "
        "salicylic acid and used in some pore-care formulations.",

    "benzoyl peroxide":
        "Benzoyl Peroxide is an acne-treatment ingredient that helps "
        "reduce acne-causing bacteria and inflammatory acne lesions.",

    "sulfur":
        "Sulfur is used in some acne products for its keratolytic "
        "and oil-absorbing properties.",

    "tea tree":
        "Tea Tree is used in skincare formulations for blemish-prone "
        "skin. Its effects and irritation potential depend on the "
        "formulation and concentration.",

    "melaleuca alternifolia leaf oil":
        "Melaleuca Alternifolia Leaf Oil, commonly known as Tea Tree "
        "Oil, is used in blemish-care formulations and may irritate "
        "some skin types.",

    "azelaic acid":
        "Azelaic Acid is used to help address blemishes, uneven skin "
        "tone, and redness associated with certain skin conditions.",

    "zinc pca":
        "Zinc PCA is used in formulations for oily skin and helps "
        "condition the skin. Its effect on sebum depends on the "
        "overall formulation.",

    "zinc gluconate":
        "Zinc Gluconate is a zinc salt used to condition the skin "
        "and in some formulations for blemish-prone skin.",

    "zinc":
        "Zinc compounds have different skincare functions depending "
        "on their chemical form. The specific ingredient should be "
        "identified before assigning a function.",

    "carnitine":
        "Carnitine is used in some skincare formulations designed "
        "for oily skin. Its effect on sebum depends on the formula.",

    "retinol":
        "Retinol is a vitamin A derivative used to improve the "
        "appearance of fine lines, uneven texture, and blemishes.",

    "retinal":
        "Retinal, also known as retinaldehyde, is a vitamin A "
        "derivative used in products targeting visible signs of aging.",

    "retinyl palmitate":
        "Retinyl Palmitate is a vitamin A derivative used in skincare "
        "formulations for conditioning and visible signs of aging.",

    "retinyl propionate":
        "Retinyl Propionate is a vitamin A derivative used in "
        "formulations targeting visible signs of aging.",

    # ------------------------------------------------------
    # OIL CONTROL AND EXFOLIATION
    # ------------------------------------------------------

    "niacinamide":
        "Niacinamide, a form of vitamin B3, helps support the skin "
        "barrier and improve the appearance of uneven skin tone "
        "and blemishes.",

    "glycolic acid":
        "Glycolic Acid is an alpha hydroxy acid (AHA) that exfoliates "
        "the skin's surface and can improve the appearance of uneven "
        "texture and tone.",

    "lactic acid":
        "Lactic Acid is an alpha hydroxy acid (AHA) that exfoliates "
        "the skin and may also help maintain skin moisture.",

    "mandelic acid":
        "Mandelic Acid is an alpha hydroxy acid used to exfoliate "
        "the skin and improve the appearance of uneven texture.",

    "gluconolactone":
        "Gluconolactone is a polyhydroxy acid (PHA) that helps "
        "exfoliate the skin and can support skin hydration.",

    "lactobionic acid":
        "Lactobionic Acid is a polyhydroxy acid used for gentle "
        "exfoliation and skin conditioning.",

    "kaolin":
        "Kaolin is a clay ingredient that absorbs excess surface oil "
        "and is commonly used in cleansing and mattifying products.",

    "bentonite":
        "Bentonite is a clay ingredient used to absorb surface oil "
        "and improve the cleansing properties of skincare products.",

    "silica":
        "Silica can absorb surface oil and help improve the texture "
        "and finish of skincare formulations.",

    "witch hazel":
        "Witch Hazel is a botanical ingredient used in some products "
        "for oily skin. Certain formulations may cause irritation "
        "or dryness.",

    "hamamelis virginiana":
        "Hamamelis Virginiana, commonly known as Witch Hazel, is a "
        "botanical ingredient used in skin-conditioning products.",

    "green tea":
        "Green Tea contains polyphenols with antioxidant properties "
        "and is used in formulations designed to condition the skin.",

    "camellia sinensis leaf extract":
        "Camellia Sinensis Leaf Extract is a green tea extract that "
        "provides antioxidant compounds and helps condition the skin.",

    # ------------------------------------------------------
    # HYDRATION AND HUMECTANTS
    # ------------------------------------------------------

    "hyaluronic acid":
        "Hyaluronic Acid is a humectant that attracts and retains "
        "water, helping maintain skin hydration.",

    "sodium hyaluronate":
        "Sodium Hyaluronate is a salt form of hyaluronic acid that "
        "helps attract and retain moisture in the skin.",

    "hydrolyzed hyaluronic acid":
        "Hydrolyzed Hyaluronic Acid is a processed form of hyaluronic "
        "acid used to help maintain skin hydration.",

    "sodium acetylated hyaluronate":
        "Sodium Acetylated Hyaluronate is a modified form of "
        "hyaluronic acid used to help condition and hydrate the skin.",

    "hydrolyzed sodium hyaluronate":
        "Hydrolyzed Sodium Hyaluronate is a form of hyaluronic acid "
        "used to support skin hydration.",

    "glycerin":
        "Glycerin is a humectant that attracts water and helps "
        "maintain skin moisture.",

    "glycerol":
        "Glycerol, also known as Glycerin, is a humectant that helps "
        "attract water and maintain skin hydration.",

    "butylene glycol":
        "Butylene Glycol is a humectant and solvent that helps "
        "maintain moisture and supports product formulation.",

    "propylene glycol":
        "Propylene Glycol is a humectant and solvent that helps "
        "maintain skin moisture. It may irritate some individuals.",

    "propanediol":
        "Propanediol helps retain moisture and acts as a solvent "
        "in skincare formulations.",

    "pentylene glycol":
        "Pentylene Glycol helps maintain skin moisture and also "
        "serves as a solvent and formulation aid.",

    "betaine":
        "Betaine is a humectant that helps maintain skin moisture "
        "and supports skin conditioning.",

    "sodium pca":
        "Sodium PCA is a component of the skin's natural moisturizing "
        "system that helps attract and retain water.",

    "pca":
        "PCA is associated with the skin's natural moisturizing "
        "factors and helps support hydration when used in suitable "
        "formulations.",

    "sodium lactate":
        "Sodium Lactate is a humectant and a component of natural "
        "moisturizing factors that helps retain skin moisture.",

    "trehalose":
        "Trehalose is a humectant that helps retain moisture and "
        "condition the skin.",

    "saccharide isomerate":
        "Saccharide Isomerate is a moisturizing ingredient that "
        "helps maintain skin hydration.",

    "beta glucan":
        "Beta-Glucan helps maintain skin moisture and may help "
        "soothe the skin.",

    "biosaccharide gum-1":
        "Biosaccharide Gum-1 is a skin-conditioning ingredient that "
        "helps maintain moisture and improve skin feel.",

    "urea":
        "Urea helps hydrate the skin. At higher concentrations, "
        "it can also help soften rough and thickened skin.",

    "hydroxyethyl urea":
        "Hydroxyethyl Urea is a humectant that helps attract water "
        "and maintain skin hydration.",

    "polyglutamic acid":
        "Polyglutamic Acid is a humectant that helps retain moisture "
        "and improve the appearance of skin hydration.",

    "amino acids":
        "Amino Acids can contribute to skin hydration and conditioning "
        "as components of natural moisturizing factors.",

    "collagen":
        "Collagen is commonly used as a skin-conditioning ingredient "
        "that helps moisturize the skin surface. Topical collagen "
        "does not necessarily rebuild collagen in deeper skin layers.",

    "hydrolyzed collagen":
        "Hydrolyzed Collagen is used as a humectant or skin-conditioning "
        "ingredient to help improve surface moisture and softness.",

    # ------------------------------------------------------
    # SKIN BARRIER AND EMOLLIENTS
    # ------------------------------------------------------

    "ceramide":
        "Ceramides are lipids that help support the skin barrier "
        "and reduce moisture loss.",

    "ceramide np":
        "Ceramide NP is a skin-identical lipid used to support the "
        "skin barrier and help retain moisture.",

    "ceramide ap":
        "Ceramide AP is a skin-identical lipid that helps support "
        "the skin barrier and maintain hydration.",

    "ceramide eop":
        "Ceramide EOP is a skin-identical lipid used to support "
        "the structure and function of the skin barrier.",

    "ceramide ns":
        "Ceramide NS is a ceramide used in skincare formulations "
        "to support the skin barrier and retain moisture.",

    "ceramide as":
        "Ceramide AS is a skin-conditioning lipid used to support "
        "the skin barrier.",

    "cholesterol":
        "Cholesterol is a skin lipid that helps support the skin "
        "barrier when combined appropriately with other lipids.",

    "fatty acids":
        "Fatty Acids help soften the skin and can support barrier "
        "function as part of a suitable lipid formulation.",

    "linoleic acid":
        "Linoleic Acid is an essential fatty acid that helps condition "
        "the skin and support its lipid barrier.",

    "linolenic acid":
        "Linolenic Acid is an essential fatty acid used in skincare "
        "to condition the skin and support its lipid barrier.",

    "stearic acid":
        "Stearic Acid is a fatty acid that primarily functions as "
        "an emollient and formulation aid.",

    "palmitic acid":
        "Palmitic Acid is a fatty acid that helps condition the skin "
        "and contributes to the texture of skincare products.",

    "squalane":
        "Squalane is an emollient that softens the skin and helps "
        "reduce moisture loss.",

    "squalene":
        "Squalene is a lipid naturally found in skin sebum and is "
        "used in skincare formulations as an emollient.",

    "petrolatum":
        "Petrolatum is an occlusive ingredient that forms a protective "
        "layer and helps reduce water loss from the skin.",

    "paraffinum liquidum":
        "Paraffinum Liquidum, also known as Mineral Oil, is an "
        "emollient and occlusive ingredient that helps reduce "
        "moisture loss.",

    "mineral oil":
        "Mineral Oil is an emollient and occlusive ingredient that "
        "helps soften the skin and reduce water loss.",

    "dimethicone":
        "Dimethicone is a silicone-based emollient that smooths the "
        "skin surface and helps reduce moisture loss.",

    "shea butter":
        "Shea Butter is an emollient that softens the skin and helps "
        "maintain moisture.",

    "butyrospermum parkii butter":
        "Butyrospermum Parkii Butter, also known as Shea Butter, "
        "helps soften the skin and reduce moisture loss.",

    "hydrogenated lecithin":
        "Hydrogenated Lecithin is a lipid-based ingredient that helps "
        "condition the skin and support formulation stability.",

    "phytosphingosine":
        "Phytosphingosine is a skin-associated lipid used in "
        "formulations designed to support the skin barrier.",

    # ------------------------------------------------------
    # SOOTHING AND SKIN COMFORT
    # ------------------------------------------------------

    "panthenol":
        "Panthenol, also known as provitamin B5, helps maintain "
        "skin moisture and supports skin conditioning.",

    "dexpanthenol":
        "Dexpanthenol is a form of panthenol that helps maintain "
        "skin moisture and supports skin conditioning.",

    "allantoin":
        "Allantoin helps condition the skin and is commonly used "
        "in formulations designed for skin comfort.",

    "centella asiatica":
        "Centella Asiatica is a botanical ingredient used to condition "
        "the skin and help soothe the skin's appearance.",

    "centella":
        "Centella is a common name for Centella Asiatica, a botanical "
        "ingredient used to condition and soothe the skin.",

    "madecassoside":
        "Madecassoside is a compound derived from Centella Asiatica "
        "used in skincare formulations to help soothe the skin.",

    "asiaticoside":
        "Asiaticoside is a Centella Asiatica compound used in "
        "skin-conditioning formulations.",

    "asiatic acid":
        "Asiatic Acid is a compound associated with Centella Asiatica "
        "and is used to condition the skin.",

    "madecassic acid":
        "Madecassic Acid is a Centella Asiatica compound used in "
        "skincare formulations to condition the skin.",

    "bisabolol":
        "Bisabolol is a skin-conditioning ingredient commonly used "
        "in formulations designed to soothe the skin.",

    "colloidal oatmeal":
        "Colloidal Oatmeal helps soothe and moisturize the skin "
        "and is commonly used in products for dry or sensitive skin.",

    "avena sativa kernel flour":
        "Avena Sativa Kernel Flour, commonly associated with oat-based "
        "skincare, helps condition and soothe the skin.",

    "dipotassium glycyrrhizate":
        "Dipotassium Glycyrrhizate is a licorice-derived ingredient "
        "used to help soothe and condition the skin.",

    "glycyrrhetinic acid":
        "Glycyrrhetinic Acid is a licorice-derived ingredient used "
        "in skincare formulations to condition the skin.",

    "aloe vera":
        "Aloe Vera is a botanical ingredient commonly used to "
        "moisturize and condition the skin.",

    "aloe barbadensis leaf juice":
        "Aloe Barbadensis Leaf Juice is an aloe-derived ingredient "
        "used to moisturize and condition the skin.",

    "ectoin":
        "Ectoin is a skin-conditioning ingredient used in formulations "
        "designed to support moisture retention and skin comfort.",

    "licorice extract":
        "Licorice Extract is a botanical ingredient used to condition "
        "the skin and improve the appearance of uneven skin tone.",

    "glycyrrhiza glabra root extract":
        "Glycyrrhiza Glabra Root Extract is a licorice-derived "
        "ingredient used to condition the skin and improve the "
        "appearance of uneven skin tone.",

    "glycyrrhiza inflata root extract":
        "Glycyrrhiza Inflata Root Extract is a licorice-derived "
        "ingredient used to condition the skin.",

    "chamomile":
        "Chamomile is a botanical ingredient used in skincare "
        "formulations to condition and soothe the skin.",

    "chamomilla recutita flower extract":
        "Chamomilla Recutita Flower Extract is a chamomile-derived "
        "ingredient used to condition and soothe the skin.",

    # ------------------------------------------------------
    # BRIGHTENING AND UNEVEN SKIN TONE
    # ------------------------------------------------------

    "vitamin c":
        "Vitamin C is an antioxidant used to help brighten the "
        "appearance of skin and improve the appearance of uneven "
        "skin tone.",

    "ascorbic acid":
        "Ascorbic Acid is a form of vitamin C with antioxidant "
        "properties that can help improve the appearance of uneven "
        "skin tone.",

    "ascorbyl glucoside":
        "Ascorbyl Glucoside is a vitamin C derivative used in "
        "skincare formulations for antioxidant support and a "
        "brighter-looking complexion.",

    "sodium ascorbyl phosphate":
        "Sodium Ascorbyl Phosphate is a vitamin C derivative used "
        "for antioxidant support and to improve the appearance "
        "of uneven skin tone.",

    "magnesium ascorbyl phosphate":
        "Magnesium Ascorbyl Phosphate is a vitamin C derivative "
        "used in formulations targeting uneven skin tone.",

    "3-o-ethyl ascorbic acid":
        "3-O-Ethyl Ascorbic Acid is a vitamin C derivative used "
        "for antioxidant support and a brighter-looking complexion.",

    "ascorbyl tetraisopalmitate":
        "Ascorbyl Tetraisopalmitate is an oil-soluble vitamin C "
        "derivative used for antioxidant support and to improve "
        "the appearance of uneven skin tone.",

    "alpha arbutin":
        "Alpha Arbutin is used in formulations designed to improve "
        "the appearance of dark spots and uneven skin tone.",

    "arbutin":
        "Arbutin is used in skincare formulations designed to improve "
        "the appearance of uneven skin tone.",

    "tranexamic acid":
        "Tranexamic Acid is used in skincare formulations designed "
        "to improve the appearance of dark spots and uneven tone.",

    "kojic acid":
        "Kojic Acid is used in formulations targeting the appearance "
        "of hyperpigmentation and uneven skin tone.",

    "4-butylresorcinol":
        "4-Butylresorcinol is used in skincare formulations designed "
        "to improve the appearance of dark spots and uneven skin tone.",

    "thiamidol":
        "Thiamidol is an ingredient used in specific skincare "
        "formulations targeting the appearance of dark spots.",

    "glabridin":
        "Glabridin is a compound found in licorice extract and is "
        "used in formulations targeting uneven skin tone.",

    "diglucosyl gallic acid":
        "Diglucosyl Gallic Acid is used in skincare formulations "
        "for antioxidant support and to improve the appearance "
        "of uneven skin tone.",

    "ferulic acid":
        "Ferulic Acid is an antioxidant used to help protect the "
        "formulation and support skin-conditioning benefits.",

    # ------------------------------------------------------
    # ANTIOXIDANTS
    # ------------------------------------------------------

    "tocopherol":
        "Tocopherol, a form of vitamin E, is an antioxidant used "
        "to help protect the formula and condition the skin.",

    "tocopheryl acetate":
        "Tocopheryl Acetate is a vitamin E derivative used for "
        "antioxidant support and skin conditioning.",

    "vitamin e":
        "Vitamin E refers to antioxidant compounds used in skincare "
        "to help protect the formula and condition the skin.",

    "ubiquinone":
        "Ubiquinone, also known as coenzyme Q10, is an antioxidant "
        "used in skincare formulations.",

    "coenzyme q10":
        "Coenzyme Q10 is an antioxidant used in skincare products "
        "designed to condition the skin and address visible signs "
        "of aging.",

    "epigallocatechin gallatyl glucoside":
        "Epigallocatechin Gallatyl Glucoside is a tea-derived "
        "polyphenol ingredient used for antioxidant support.",

    "green tea extract":
        "Green Tea Extract contains antioxidant compounds and is "
        "used to condition the skin.",

    # ------------------------------------------------------
    # AGING AND FIRMNESS
    # ------------------------------------------------------

    "peptide":
        "Peptides are a broad group of ingredients used in skincare "
        "formulations targeting the appearance of fine lines and "
        "skin firmness. Their functions vary by peptide.",

    "palmitoyl tripeptide-1":
        "Palmitoyl Tripeptide-1 is a peptide used in skincare "
        "formulations targeting the appearance of aging.",

    "palmitoyl tetrapeptide-7":
        "Palmitoyl Tetrapeptide-7 is a peptide used in skin-conditioning "
        "formulations targeting visible signs of aging.",

    "palmitoyl pentapeptide-4":
        "Palmitoyl Pentapeptide-4 is a peptide used in formulations "
        "designed to improve the appearance of fine lines.",

    "copper tripeptide-1":
        "Copper Tripeptide-1 is a peptide complex used in skincare "
        "formulations for skin conditioning.",

    "acetyl hexapeptide-8":
        "Acetyl Hexapeptide-8 is a peptide used in formulations "
        "targeting the appearance of expression lines.",

    "bakuchiol":
        "Bakuchiol is a plant-derived skincare ingredient used in "
        "formulations targeting visible signs of aging and uneven "
        "skin texture.",

    "adenosine":
        "Adenosine is used in skincare formulations targeting the "
        "appearance of fine lines and other visible signs of aging.",

    # ------------------------------------------------------
    # UV FILTERS AND SUN PROTECTION
    # ------------------------------------------------------

    "zinc oxide":
        "Zinc Oxide is a mineral UV filter used in sunscreen "
        "formulations to protect against UVA and UVB radiation.",

    "titanium dioxide":
        "Titanium Dioxide can function as a mineral UV filter in "
        "sunscreen formulations, particularly for UVB and some UVA.",

    "avobenzone":
        "Avobenzone, also known as Butyl Methoxydibenzoylmethane, "
        "is a UV filter used primarily for UVA protection.",

    "butyl methoxydibenzoylmethane":
        "Butyl Methoxydibenzoylmethane, commonly known as Avobenzone, "
        "is a UV filter used primarily for UVA protection.",

    "octocrylene":
        "Octocrylene is a UV filter used primarily for UVB protection "
        "and can help stabilize certain other UV filters.",

    "octinoxate":
        "Octinoxate, also known as Ethylhexyl Methoxycinnamate, "
        "is a UV filter used primarily for UVB protection.",

    "ethylhexyl methoxycinnamate":
        "Ethylhexyl Methoxycinnamate, commonly known as Octinoxate, "
        "is a UV filter used primarily for UVB protection.",

    "homosalate":
        "Homosalate is a UV filter used primarily for UVB protection.",

    "ethylhexyl salicylate":
        "Ethylhexyl Salicylate, also known as Octisalate, is a UV "
        "filter used primarily for UVB protection.",

    "octisalate":
        "Octisalate is a common name for Ethylhexyl Salicylate, "
        "a UV filter used primarily for UVB protection.",

    "ethylhexyl triazone":
        "Ethylhexyl Triazone is a UV filter used primarily for "
        "UVB protection.",

    "phenylbenzimidazole sulfonic acid":
        "Phenylbenzimidazole Sulfonic Acid, also known as Ensulizole, "
        "is a UV filter used primarily for UVB protection.",

    "ensulizole":
        "Ensulizole is a common name for Phenylbenzimidazole "
        "Sulfonic Acid, a UV filter used primarily for UVB protection.",

    "bis-ethylhexyloxyphenol methoxyphenyl triazine":
        "Bis-Ethylhexyloxyphenol Methoxyphenyl Triazine is a "
        "broad-spectrum UV filter that protects against UVA and UVB.",

    "bemotrizinol":
        "Bemotrizinol is a broad-spectrum UV filter used for UVA "
        "and UVB protection.",

    "diethylamino hydroxybenzoyl hexyl benzoate":
        "Diethylamino Hydroxybenzoyl Hexyl Benzoate is a UV filter "
        "used primarily for UVA protection.",

    "dihydroxybenzophenone":
        "Dihydroxybenzophenone is a chemical name associated with "
        "certain UV-filter compounds. Verify the exact INCI identity "
        "before assigning a specific protection function.",

    "ecamsule":
        "Ecamsule is a UV filter used primarily for UVA protection.",

    "methylene bis-benzotriazolyl tetramethylbutylphenol":
        "Methylene Bis-Benzotriazolyl Tetramethylbutylphenol is a "
        "broad-spectrum UV filter used for UVA and UVB protection.",

    "bisoctrizole":
        "Bisoctrizole is a common name for Methylene Bis-Benzotriazolyl "
        "Tetramethylbutylphenol, a broad-spectrum UV filter.",

    "isoamyl p-methoxycinnamate":
        "Isoamyl p-Methoxycinnamate is a UV filter used primarily "
        "for UVB protection.",

    "polysilicone-15":
        "Polysilicone-15 is a UV filter used primarily for UVB "
        "protection in sunscreen formulations."
}


# ==========================================================
# Extract Main Ingredients
# ==========================================================

def extract_main_ingredients(ingredients, max_items=5):
    """
    Identifies active ingredients present in the Ingredients field.

    Note:
    The results represent identified active ingredients,
    not ingredients determined to be primary based on concentration.
    """

    if not ingredients:
        return []

    ingredient_text = str(ingredients).lower()
    found = []

    # Sort by term length to prioritize specific ingredient names,
    # such as Centella Asiatica before Centella.
    ingredient_names = sorted(
        ACTIVE_INFO.keys(),
        key=len,
        reverse=True
    )

    for ingredient in ingredient_names:
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(ingredient)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, ingredient_text):
            found.append(ingredient.title())

        if len(found) >= max_items:
            break

    return found


# ==========================================================
# Generate Recommendation Reason
# ==========================================================

def generate_reason(ingredients):
    """
    Generates a recommendation reason based on active ingredients
    identified in the product's ingredient data.

    This function does not evaluate ingredient suitability against
    the user's selected skin type and skin concern.
    """

    if not ingredients:
        return (
            "The product was selected based on the similarity "
            "between its product profile and the search criteria."
        )

    ingredient_text = str(ingredients).lower()
    reasons = []

    ingredient_names = sorted(
        ACTIVE_INFO.keys(),
        key=len,
        reverse=True
    )

    for ingredient in ingredient_names:
        pattern = (
            r"(?<![a-z0-9])"
            + re.escape(ingredient)
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, ingredient_text):
            reasons.append(ACTIVE_INFO[ingredient])

        if len(reasons) >= 3:
            break

    if not reasons:
        return (
            "The product was selected based on the similarity "
            "between its product profile and the search criteria."
        )

    return " ".join(reasons)


# ==========================================================
# Format Product
# ==========================================================

def format_product(product):
    """
    Formats product information for the API response.
    """

    ingredients = product.get("Ingredients", "")

    return {
        "product_name": product["Product_Name"],

        "category": product["Product_Category"],

        "main_ingredients": extract_main_ingredients(
            ingredients
        ),

        "reason": generate_reason(
            ingredients
        ),

        "skin_type": product["Skin_Type"],

        "skin_concern": product["Skin_Concern"],

        "active_ingredients": product.get("Active_Ingredients", "") or ""
    }