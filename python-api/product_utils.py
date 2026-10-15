"""
Utility for formatting product recommendation results.

Used to:
1. Identify active ingredients from the Ingredients column.
2. Display identified active ingredients.
3. Generate recommendation reasons based on
   identified ingredients.

This utility does not modify the Content-Based Filtering method.
Recommendations still use TF-IDF and cosine similarity.
"""

import re

# ==========================================================
# Active Ingredients Dictionary
# ==========================================================

ACTIVE_INFO = {
    "salicylic acid":
        "Salicylic Acid helps exfoliate pores and supports "
        "acne-prone skin care.",

    "benzoyl peroxide":
        "Benzoyl Peroxide is used in acne treatment products.",

    "sulfur":
        "Sulfur helps support acne-prone skin care.",

    "tea tree":
        "Tea Tree is used in products formulated for acne-prone skin.",

    "niacinamide":
        "Niacinamide helps maintain skin barrier function and "
        "improve the appearance of blemishes and uneven skin tone.",

    "ceramide":
        "Ceramide helps maintain skin barrier function and "
        "retain skin moisture.",

    "panthenol":
        "Panthenol helps maintain skin moisture and soothe the skin.",

    "centella asiatica":
        "Centella Asiatica helps soothe the skin.",

    "centella":
        "Centella helps soothe the skin.",

    "madecassoside":
        "Madecassoside helps soothe the skin.",

    "allantoin":
        "Allantoin helps soothe the skin and maintain its condition.",

    "hyaluronic acid":
        "Hyaluronic Acid helps retain skin moisture.",

    "sodium hyaluronate":
        "Sodium Hyaluronate helps maintain skin hydration.",

    "glycerin":
        "Glycerin helps attract and retain skin moisture.",

    "betaine":
        "Betaine helps maintain skin moisture.",

    "squalane":
        "Squalane helps maintain skin moisture and reduce "
        "water loss from the skin surface.",

    "cholesterol":
        "Cholesterol helps support the skin barrier function.",

    "fatty acids":
        "Fatty Acids help support skin barrier function.",

    "zinc pca":
        "Zinc PCA is used in products formulated for oily skin.",

    "zinc":
        "Zinc is used in various skincare formulations.",

    "glycolic acid":
        "Glycolic Acid helps exfoliate the skin's surface.",

    "lactic acid":
        "Lactic Acid helps exfoliate the skin and may also "
        "support skin moisture.",

    "alpha arbutin":
        "Alpha Arbutin helps improve the appearance of "
        "hyperpigmentation.",

    "tranexamic acid":
        "Tranexamic Acid is used to help improve the appearance "
        "of blemishes and uneven skin tone.",

    "kojic acid":
        "Kojic Acid is used in products designed to help "
        "improve the appearance of hyperpigmentation.",

    "vitamin c":
        "Vitamin C helps brighten the appearance of the skin "
        "and improve the appearance of blemishes.",

    "azelaic acid":
        "Azelaic Acid is used in skincare products for acne-prone "
        "skin and uneven skin tone.",

    "retinal":
        "Retinal is used in products formulated to address "
        "visible signs of aging.",

    "retinol":
        "Retinol helps improve the appearance of fine lines "
        "and other visible signs of aging.",

    "peptide":
        "Peptide is used in skincare products to support "
        "the appearance of firmer skin.",

    "bakuchiol":
        "Bakuchiol is used in products formulated to address "
        "visible signs of aging.",

    "adenosine":
        "Adenosine is used in products formulated to address "
        "fine lines and other visible signs of aging.",

    "zinc oxide":
        "Zinc Oxide is a UV filter used in sunscreen formulations.",

    "titanium dioxide":
        "Titanium Dioxide can function as a UV filter "
        "in sunscreen formulations.",

    "avobenzone":
        "Avobenzone is a UV filter used for UVA protection.",

    "octocrylene":
        "Octocrylene is a UV filter used in sunscreen formulations.",

    "octinoxate":
        "Octinoxate is a UV filter used in sunscreen formulations."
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

        "skin_concern": product["Skin_Concern"]
    }