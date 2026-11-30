@extends('layouts.app')

@section('title', 'Get To Know - SkinMatch')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/getknow.css') }}">
@endpush

@section('content')

<div class="getknow-page">
    <div class="getknow-container">

        {{-- HERO --}}
        <div class="getknow-hero">

            <span class="getknow-tag">Skin Education</span>

            <h1>Get To Know Your Skin</h1>

            <p>
                Learn about the different skin types and common skin concerns
                to better understand what your skin needs.
            </p>

        </div>

        {{-- SKIN TYPES --}}
        <section class="info-section">
            <h2 class="section-title">Skin Types</h2>

            <p class="section-description">
                Understanding your skin type is the first step to building
                an effective skincare routine.
            </p>

            <div class="info-grid">
                <div class="info-card">
                    <img src="{{ asset('images/skin-type/normal.png') }}"
                         alt="Normal skin"
                         class="info-image">
                    <h3>Normal</h3>
                    <p>Balanced skin with minimal issues. Neither too oily nor too dry.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-type/dry.jpg') }}"
                         alt="Dry skin"
                         class="info-image">
                    <h3>Dry</h3>
                    <p>Lacks moisture, may feel tight or flaky. Needs hydrating and nourishing ingredients.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-type/oily.png') }}"
                         alt="Oily skin"
                         class="info-image">
                    <h3>Oily</h3>
                    <p>Produces excess sebum, often appearing shiny or greasy. Prone to enlarged pores.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-type/combi.png') }}"
                         alt="Combination skin"
                         class="info-image">
                    <h3>Combination</h3>
                    <p>Oily T-zone (forehead, nose, chin) with normal or dry cheeks.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-type/sensitive.jpg') }}"
                         alt="Sensitive skin"
                         class="info-image">
                    <h3>Sensitive</h3>
                    <p>Easily irritated, reactive to ingredients or environmental factors. Needs soothing care.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-type/acne-prone.png') }}"
                         alt="Acne-prone skin"
                         class="info-image">
                    <h3>Acne-Prone</h3>
                    <p>Prone to breakouts and clogged pores. Needs non-comedogenic and clarifying products.</p>
                </div>
            </div>
        </section>

        {{-- SKIN CONCERNS --}}
        <section class="info-section">
            <h2 class="section-title">Common Skin Concerns</h2>

            <p class="section-description">
                Skin concerns are specific issues you want to address with your skincare routine.
                You can have more than one concern at a time.
            </p>

            <div class="info-grid">
                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/1acne.png') }}"
                         alt="Acne"
                         class="info-image">
                    <h3>Acne</h3>
                    <p>Breakouts and pimples caused by clogged pores and bacteria.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/2clogged_pores.jpg') }}"
                         alt="Clogged pores"
                         class="info-image">
                    <h3>Clogged Pores</h3>
                    <p>Pores blocked by oil and dead skin cells, leading to congestion.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/3blackheads.png') }}"
                         alt="Blackheads"
                         class="info-image">
                    <h3>Blackheads</h3>
                    <p>Open clogged pores with oxidized dark surfaces.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/4whiteheads.png') }}"
                         alt="Whiteheads"
                         class="info-image">
                    <h3>Whiteheads</h3>
                    <p>Closed clogged pores with small white bumps under the skin.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/5excessoil.png') }}"
                         alt="Excess oil"
                         class="info-image">
                    <h3>Excess Oil</h3>
                    <p>Excessive sebum production resulting in shiny and greasy skin.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/6irritation.jpg') }}"
                         alt="Irritation"
                         class="info-image">
                    <h3>Irritation Skin</h3>
                    <p>Skin that becomes easily irritated by products or environment.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/7dehydrated.jpg') }}"
                         alt="Dehydrated skin"
                         class="info-image">
                    <h3>Dehydrated Skin</h3>
                    <p>Skin lacking water content, which can affect any skin type.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/8sensitive.jpg') }}"
                         alt="Sensitive skin"
                         class="info-image">
                    <h3>Sensitive Skin</h3>
                    <p>Skin that reacts easily to products or environmental factors.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/9damaged_skin_barrier.png') }}"
                         alt="Damaged skin barrier"
                         class="info-image">
                    <h3>Damaged Skin Barrier</h3>
                    <p>A weakened barrier that struggles to retain moisture and protect skin.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/10mild_acne.png') }}"
                         alt="Mild acne"
                         class="info-image">
                    <h3>Mild Acne</h3>
                    <p>Mild breakouts with occasional pimples and minor inflammation.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/11dull_skin.jpg') }}"
                         alt="Dull skin"
                         class="info-image">
                    <h3>Dull Skin</h3>
                    <p>Skin that lacks brightness or radiance.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/12redness.png') }}"
                         alt="Redness"
                         class="info-image">
                    <h3>Redness</h3>
                    <p>Red or uncomfortable skin associated with irritation or inflammation.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/13uneven.jpg') }}"
                         alt="Uneven skin tone"
                         class="info-image">
                    <h3>Uneven Skin Tone</h3>
                    <p>Skin tone that appears inconsistent across different areas of the face.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/14hyperpigmentation.png') }}"
                         alt="Hyperpigmentation"
                         class="info-image">
                    <h3>Hyperpigmentation</h3>
                    <p>Darker areas of skin associated with increased melanin production.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/15acne_marks.jpg') }}"
                         alt="Acne marks"
                         class="info-image">
                    <h3>Acne Marks</h3>
                    <p>Marks or discoloration that remain after acne has healed.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/16inflammed_acne.png') }}"
                         alt="Inflamed acne"
                         class="info-image">
                    <h3>Inflamed Acne</h3>
                    <p>Acne lesions that appear red, swollen, tender, or painful.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/17early_aging.png') }}"
                         alt="Early signs of aging"
                         class="info-image">
                    <h3>Early Aging</h3>
                    <p>Early visible changes in the skin associated with the aging process.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/18_fine_lines.jpg') }}"
                         alt="Fine lines"
                         class="info-image">
                    <h3>Fine Lines</h3>
                    <p>Small, shallow lines that may appear as the skin ages.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/19dark_spots.png') }}"
                         alt="Dark spots"
                         class="info-image">
                    <h3>Dark Spots</h3>
                    <p>Visible darker spots or patches on the skin surface.</p>
                </div>

                <div class="info-card">
                    <img src="{{ asset('images/skin-concern/20_uv.jpg') }}"
                         alt="UV exposure"
                         class="info-image">
                    <h3>UV Exposure</h3>
                    <p>Exposure to ultraviolet radiation that can cause skin damage and premature aging.</p>
                </div>
            </div>
        </section>

        {{-- BASIC SKINCARE ROUTINE --}}
        <section class="info-section">
            <h2 class="section-title">Basic Skincare Routine</h2>

            <p class="section-description">
                A simple daily skincare routine helps maintain healthy skin and
                supports the effectiveness of skincare products.
            </p>

            <div class="info-grid">
                <div class="info-card">
                    <h3>Cleanser</h3>
                    <p>
                        Cleanse your face twice a day to remove dirt, oil,
                        sunscreen, and makeup without stripping the skin.
                    </p>
                </div>

                <div class="info-card">
                    <h3>Moisturizer</h3>
                    <p>
                        Moisturize every day to keep the skin hydrated and maintain
                        a healthy skin barrier, regardless of your skin type.
                    </p>
                </div>

                <div class="info-card">
                    <h3>Sunscreen</h3>
                    <p>
                        Apply sunscreen every morning to help protect the skin
                        from UV damage, premature aging, and hyperpigmentation.
                    </p>
                </div>
            </div>
        </section>

        {{-- ACTIVE INGREDIENTS (linked from the recommendation form) --}}
        <section class="info-section" id="kandungan-aktif">
            <h2 class="section-title">Kandungan Aktif</h2>

            <p class="section-description">
                Kandungan aktif berikut dapat dipilih pada halaman rekomendasi.
                Setiap kandungan dipetakan ke masalah kulit yang dapat dibantunya.
            </p>

            <div class="info-grid">
                @foreach (config('active_ingredients', []) as $active)
                    <div class="info-card active-card">
                        <h3>{{ $active['label'] }}</h3>
                        <p>{{ $active['function'] }}</p>

                        <small class="active-concern-label">Membantu masalah kulit:</small>
                        <div class="active-concerns">
                            @foreach ($active['concerns'] as $concern)
                                <span class="active-concern">{{ ucwords($concern) }}</span>
                            @endforeach
                        </div>
                    </div>
                @endforeach
            </div>
        </section>

        {{-- RECOMMENDATION BUTTON --}}
        <div class="recommendation-action">
            <a href="{{ route('recommendation.index') }}"
                class="btn-get-recommendation">
                Get My Recommendation
                <span class="arrow">&rarr;</span>
            </a>
        </div>

    </div>
</div>

@endsection