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

            <h1>
                Your Personalized Skincare Routine
            </h1>

            <p>
                Based on your skin profile, SkinMatch has selected the most suitable skincare routine for you.
            </p>

        </div>

        {{-- PROFILE --}}
        <div class="profile-card glass">

            <div class="profile-item">
                <h4>Skin Type</h4>
                <span class="profile-value">
                    {{ ucfirst($input['skin_type']) }}
                </span>
            </div>

            <div class="profile-item">
                <h4>Skin Concern</h4>
                <div class="ingredient-list">
                    @foreach($input['skin_concern'] as $concern)
                        <span class="ingredient">
                            {{ ucwords(str_replace('-', ' ', $concern)) }}
                        </span>
                    @endforeach
                </div>
            </div>

            <div class="profile-item match-summary">
                <h4>Average Match</h4>

                <div class="match-percent">
                    {{ number_format($summary['average_match_percentage'], 2) }}%
                </div>

                <div class="match-bar-track">
                    <div
                        class="match-bar-fill"
                        style="width: {{ min(100, max(0, $summary['average_match_percentage'])) }}%">
                    </div>
                </div>

                <p class="match-note">
                    Based on {{ $summary['product_count'] }} recommended products
                </p>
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

                    <div class="product-card">

                        <div class="product-header">

                            <div>

                                <small class="product-category">
                                    {{ strtoupper($product['category']) }}
                                </small>

                                <h3>
                                    {{ $product['product_name'] }}
                                </h3>

                            </div>

                        </div>

                        <div class="divider"></div>

                        <h5>Main Ingredients</h5>

                        <div class="ingredient-list">

                            @foreach($product['main_ingredients'] as $ingredient)

                                <span class="ingredient">
                                    {{ $ingredient }}
                                </span>

                            @endforeach

                        </div>

                        <div class="divider"></div>

                        <h5>Why this product?</h5>

                        <p class="product-reason">
                            {{ $product['reason'] }}
                        </p>

                        <div class="divider"></div>

                        <div class="product-footer">

                            <div>

                                <small>Suitable Skin Type</small>

                                <p>
                                    {{ ucwords($product['skin_type']) }}
                                </p>

                            </div>

                            <div>

                                <small>Targets</small>

                                <p>
                                    {{ ucwords($product['skin_concern']) }}
                                </p>

                            </div>

                        </div>

                    </div>

                @else

                    <div class="product-card">

                        <div class="product-header">

                            <div>

                                <small class="product-category">
                                    {{ strtoupper($key) }}
                                </small>

                                <h3>
                                    No Recommendation
                                </h3>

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
                class="btn-recommend">

                Try Another Recommendation

            </a>

        </div>

    </div>

</div>

@endsection

@push('scripts')
<script src="{{ asset('js/result.js') }}"></script>
@endpush