<?php

/*
|--------------------------------------------------------------------------
| Selectable active ingredients
|--------------------------------------------------------------------------
| Single source for the optional active ingredient picker
| (recommendation.blade.php) and the "Active Ingredients" section on the
| Get to Know page (getknow.blade.php).
|
| key       : value sent to FastAPI (must match python-api/query_config.py)
| label     : display name
| function  : short explanation
| concerns  : skin concerns that list this active in ACTIVE_INGREDIENTS
|             (python-api/query_config.py)
*/

return [
    'niacinamide' => [
        'label' => 'Niacinamide',
        'function' => 'Brightens skin, fades dark spots, and controls oil',
        'concerns' => ['acne', 'clogged pores', 'blackheads', 'excess oil', 'mild acne', 'inflamed acne', 'damaged skin barrier', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots', 'early aging', 'fine lines'],
    ],
    'centella asiatica' => [
        'label' => 'Centella Asiatica',
        'function' => 'Calms redness and irritation',
        'concerns' => ['inflamed acne', 'sensitive skin', 'irritation skin', 'redness'],
    ],
    'allantoin' => [
        'label' => 'Allantoin',
        'function' => 'Soothes and softens the skin',
        'concerns' => ['inflamed acne', 'sensitive skin', 'irritation skin', 'redness'],
    ],
    'hyaluronic acid' => [
        'label' => 'Hyaluronic Acid',
        'function' => 'Hydrates and helps the skin hold water',
        'concerns' => ['dehydrated skin', 'early aging', 'fine lines'],
    ],
    'panthenol' => [
        'label' => 'Panthenol (Vitamin B5)',
        'function' => 'Moisturizes and supports skin barrier recovery',
        'concerns' => ['inflamed acne', 'dehydrated skin', 'sensitive skin', 'irritation skin', 'damaged skin barrier', 'redness'],
    ],
    'ceramide' => [
        'label' => 'Ceramide',
        'function' => 'Strengthens the skin barrier',
        'concerns' => ['sensitive skin', 'damaged skin barrier'],
    ],
    'salicylic acid' => [
        'label' => 'Salicylic Acid (BHA)',
        'function' => 'Clears pores and helps treat acne',
        'concerns' => ['acne', 'clogged pores', 'blackheads', 'whiteheads', 'excess oil', 'mild acne', 'inflamed acne'],
    ],
    'vitamin c' => [
        'label' => 'Vitamin C',
        'function' => 'Brightens skin and provides antioxidant care',
        'concerns' => ['dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots', 'early aging', 'fine lines', 'uv exposure'],
    ],
    'tranexamic acid' => [
        'label' => 'Tranexamic Acid',
        'function' => 'Fades acne marks and dark spots',
        'concerns' => ['uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots'],
    ],
    'lactic acid' => [
        'label' => 'Lactic Acid (AHA)',
        'function' => 'Gently exfoliates and moisturizes',
        'concerns' => ['clogged pores', 'blackheads', 'whiteheads', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks'],
    ],
    'tocopherol' => [
        'label' => 'Vitamin E (Tocopherol)',
        'function' => 'Provides antioxidant care and moisturizes',
        'concerns' => ['dull skin', 'early aging', 'fine lines', 'uv exposure'],
    ],
    'zinc pca' => [
        'label' => 'Zinc PCA',
        'function' => 'Controls oil and helps treat acne',
        'concerns' => ['acne', 'excess oil', 'mild acne'],
    ],
    'glycolic acid' => [
        'label' => 'Glycolic Acid (AHA)',
        'function' => 'Exfoliates and smooths skin texture',
        'concerns' => ['clogged pores', 'blackheads', 'whiteheads', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks'],
    ],
    'urea' => [
        'label' => 'Urea',
        'function' => 'Moisturizes dry, rough skin',
        'concerns' => ['dehydrated skin', 'damaged skin barrier'],
    ],
    'alpha arbutin' => [
        'label' => 'Alpha Arbutin',
        'function' => 'Brightens and evens out skin tone',
        'concerns' => ['dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots'],
    ],
    'aloe vera' => [
        'label' => 'Aloe Vera',
        'function' => 'Soothes and cools the skin',
        'concerns' => ['sensitive skin', 'irritation skin', 'redness'],
    ],
];
