@extends('layouts.app')

@section('title', 'Recommendation Result')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/result.css') }}">
@endpush

@section('content')

<div class="result-page">
    <div class="result-container">

        {{-- HERO --}}
        <div class="result-hero">
            <span class="recommendation-tag">
                Recommendation Ready
            </span>

            <h1>Your Personalized Skincare Routine</h1>

            <p>
                Based on your skin profile, SkinMatch has selected the most suitable skincare routine for you.
            </p>
        </div>

        {{-- PROFILE --}}
        @php
            $rawSkinType = $input['skin_type'] ?? 'normal';
            $skinType = strtolower(trim((string) $rawSkinType));

            $skinTypeColors = [
                'normal' => '#FFFFFF',
                'oily' => '#FFF3A6',
                'berminyak' => '#FFF3A6',
                'dry' => '#D6EEFF',
                'kering' => '#D6EEFF',
                'acne-prone' => '#D8F3DC',
                'acne prone' => '#D8F3DC',
                'sensitive' => '#FFE0EC',
                'combination' => '#FFE0BD',
                'kombinasi' => '#FFE0BD',
            ];

            $skinTypeBorderColors = [
                'normal' => '#B8B8B8',
                'oily' => '#E8C84A',
                'berminyak' => '#E8C84A',
                'dry' => '#83C5F2',
                'kering' => '#83C5F2',
                'acne-prone' => '#75B987',
                'acne prone' => '#75B987',
                'sensitive' => '#E99AB7',
                'combination' => '#F2A05A',
                'kombinasi' => '#F2A05A',
            ];

            $skinTypeColor = $skinTypeColors[$skinType] ?? '#FFFFFF';
            $skinTypeBorder = $skinTypeBorderColors[$skinType] ?? '#B8B8B8';

            $rawConcerns = $input['skin_concern'] ?? [];

            $skinConcerns = is_array($rawConcerns)
                ? $rawConcerns
                : [$rawConcerns];

            $skinConcerns = array_filter($skinConcerns, function ($concern) {
                return is_scalar($concern) && trim((string) $concern) !== '';
            });
        @endphp

        <div class="profile-card">

            <div class="profile-item">
                <h4>Skin Type</h4>

                <div class="profile-tags">
                    <span
                        class="profile-value"
                        style="background-color: {{ $skinTypeColor }}; border-color: {{ $skinTypeBorder }};"
                    >
                        {{ ucwords(str_replace('-', ' ', (string) $rawSkinType)) }}
                    </span>
                </div>
            </div>

            <div class="profile-item">
                <h4>Skin Concerns</h4>

                <div class="profile-tags">
                    @forelse($skinConcerns as $concern)
                        <span class="profile-value">
                            {{ ucwords(str_replace('-', ' ', (string) $concern)) }}
                        </span>
                    @empty
                        <span class="profile-value">No concerns selected</span>
                    @endforelse
                </div>
            </div>

        </div>

        @php
            $categories = [
                'facewash',
                'moisturizer',
                'sunscreen',
            ];
        @endphp

        {{-- PRODUCTS --}}
        <div class="result-grid">

            @foreach($categories as $key)

                @php
                    $product = $data[$key] ?? null;
                @endphp

                @if($product)

                    <div
                        class="product-card"
                        style="--product-border: {{ $skinTypeBorder }}; border-color: {{ $skinTypeBorder }};"
                    >

                        <div class="product-header">
                            <div>
                                <small class="product-category">
                                    {{ strtoupper($product['category'] ?? $key) }}
                                </small>

                                <h3>
                                    {{ $product['product_name'] ?? 'Unnamed Product' }}
                                </h3>

                                @if(
                                    isset($product['similarity']) &&
                                    is_numeric($product['similarity'])
                                )
                                    <p class="product-similarity">
                                        Similarity: {{ number_format((float) $product['similarity'], 3) }}
                                    </p>
                                @endif
                            </div>
                        </div>

                        <div class="divider"></div>

                        <h5>Main Ingredients</h5>

                        <div class="ingredient-list">
                            @php
                                $mainIngredients = $product['main_ingredients'] ?? [];

                                if (is_string($mainIngredients)) {
                                    $mainIngredients = [$mainIngredients];
                                }

                                if (!is_array($mainIngredients)) {
                                    $mainIngredients = [];
                                }
                            @endphp

                            @forelse($mainIngredients as $ingredient)
                                <span class="ingredient">
                                    {{ $ingredient }}
                                </span>
                            @empty
                                <span>No ingredient information available.</span>
                            @endforelse
                        </div>

                        <div class="divider"></div>

                        <h5>Why this product?</h5>

                        <p class="product-reason">
                            {{ $product['reason'] ?? 'No product explanation available.' }}
                        </p>

                        <div class="divider"></div>

                        <div class="product-footer">
                            <div>
                                <small>Suitable Skin Type</small>
                                <p>
                                    {{ ucwords(str_replace('-', ' ', (string) ($product['skin_type'] ?? 'Not specified'))) }}
                                </p>
                            </div>

                            <div>
                                <small>Targets</small>
                                <p>
                                    {{ ucwords(str_replace('-', ' ', (string) ($product['skin_concern'] ?? 'Not specified'))) }}
                                </p>
                            </div>
                        </div>

                    </div>

                @else

                    <div
                        class="product-card"
                        style="--product-border: {{ $skinTypeBorder }}; border-color: {{ $skinTypeBorder }};"
                    >
                        <div class="product-header">
                            <div>
                                <small class="product-category">
                                    {{ strtoupper($key) }}
                                </small>

                                <h3>No Recommendation</h3>
                            </div>
                        </div>

                        <div class="divider"></div>

                        <p class="product-reason">
                            Sorry, no suitable product was found for this category based on your selected skin profile.
                        </p>
                    </div>

                @endif

            @endforeach

        </div>

        {{-- ACTION --}}
        <div class="action">
            <a
                href="{{ route('recommendation.index') }}"
                class="btn-recommend"
            >
                Try Another Recommendation
            </a>
        </div>

    </div>
</div>

@endsection

@push('scripts')
<script src="{{ asset('js/result.js') }}"></script>
@endpush