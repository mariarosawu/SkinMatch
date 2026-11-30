<?php

/*
|--------------------------------------------------------------------------
| Selectable active ingredients
|--------------------------------------------------------------------------
| Single source for the optional active ingredient picker
| (recommendation.blade.php) and the "Kandungan Aktif" section on the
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
        'function' => 'Mencerahkan, menyamarkan noda, mengontrol minyak',
        'concerns' => ['acne', 'clogged pores', 'blackheads', 'excess oil', 'mild acne', 'inflamed acne', 'damaged skin barrier', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots', 'early aging', 'fine lines'],
    ],
    'centella asiatica' => [
        'label' => 'Centella Asiatica',
        'function' => 'Menenangkan kulit kemerahan atau iritasi',
        'concerns' => ['inflamed acne', 'sensitive skin', 'irritation skin', 'redness'],
    ],
    'allantoin' => [
        'label' => 'Allantoin',
        'function' => 'Menenangkan dan melembutkan kulit',
        'concerns' => ['inflamed acne', 'sensitive skin', 'irritation skin', 'redness'],
    ],
    'hyaluronic acid' => [
        'label' => 'Hyaluronic Acid',
        'function' => 'Menghidrasi, mengikat air di kulit',
        'concerns' => ['dehydrated skin', 'early aging', 'fine lines'],
    ],
    'panthenol' => [
        'label' => 'Panthenol (Vitamin B5)',
        'function' => 'Melembapkan dan membantu pemulihan barrier',
        'concerns' => ['inflamed acne', 'dehydrated skin', 'sensitive skin', 'irritation skin', 'damaged skin barrier', 'redness'],
    ],
    'ceramide' => [
        'label' => 'Ceramide',
        'function' => 'Memperkuat skin barrier',
        'concerns' => ['sensitive skin', 'damaged skin barrier'],
    ],
    'salicylic acid' => [
        'label' => 'Salicylic Acid (BHA)',
        'function' => 'Membersihkan pori, membantu atasi jerawat',
        'concerns' => ['acne', 'clogged pores', 'blackheads', 'whiteheads', 'excess oil', 'mild acne', 'inflamed acne'],
    ],
    'vitamin c' => [
        'label' => 'Vitamin C',
        'function' => 'Mencerahkan dan antioksidan',
        'concerns' => ['dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots', 'early aging', 'fine lines', 'uv exposure'],
    ],
    'tranexamic acid' => [
        'label' => 'Tranexamic Acid',
        'function' => 'Menyamarkan bekas jerawat dan noda gelap',
        'concerns' => ['uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots'],
    ],
    'lactic acid' => [
        'label' => 'Lactic Acid (AHA)',
        'function' => 'Eksfoliasi lembut dan melembapkan',
        'concerns' => ['clogged pores', 'blackheads', 'whiteheads', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks'],
    ],
    'tocopherol' => [
        'label' => 'Vitamin E (Tocopherol)',
        'function' => 'Antioksidan, melembapkan',
        'concerns' => ['dull skin', 'early aging', 'fine lines', 'uv exposure'],
    ],
    'zinc pca' => [
        'label' => 'Zinc PCA',
        'function' => 'Mengontrol minyak, membantu atasi jerawat',
        'concerns' => ['acne', 'excess oil', 'mild acne'],
    ],
    'glycolic acid' => [
        'label' => 'Glycolic Acid (AHA)',
        'function' => 'Eksfoliasi, meratakan tekstur kulit',
        'concerns' => ['clogged pores', 'blackheads', 'whiteheads', 'dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks'],
    ],
    'urea' => [
        'label' => 'Urea',
        'function' => 'Melembapkan kulit kering dan kasar',
        'concerns' => ['dehydrated skin', 'damaged skin barrier'],
    ],
    'alpha arbutin' => [
        'label' => 'Alpha Arbutin',
        'function' => 'Mencerahkan, meratakan warna kulit',
        'concerns' => ['dull skin', 'uneven skin tone', 'hyperpigmentation', 'acne marks', 'dark spots'],
    ],
    'aloe vera' => [
        'label' => 'Aloe Vera',
        'function' => 'Menenangkan dan menyejukkan kulit',
        'concerns' => ['sensitive skin', 'irritation skin', 'redness'],
    ],
];
