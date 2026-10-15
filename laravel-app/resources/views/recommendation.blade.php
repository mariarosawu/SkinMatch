@extends('layouts.app')

@section('title', 'Recommendation - SkinMatch')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/recommendation.css') }}">
@endpush

@section('content')

<div class="recommendation-page">

    <div class="recommendation-container">

        {{-- HERO --}}
        <div class="recommendation-hero">
            <span class="recommendation-tag">
                <i class="fa-solid fa-sparkles"></i> Personalized Skin Check
            </span>

            <h1>Find Your Perfect Routine</h1>

            <p>
                Select your skin type and any concerns you want to address.
                Our algorithm will match you with the most suitable products.
            </p>

            <div class="learn-banner">
                <span>Not sure about your skin type?</span>
                <a href="{{ route('getknow') }}" class="learn-link">
                    Read the Skin Guide <i class="fa-solid fa-arrow-right"></i>
                </a>
            </div>
        </div>

        @if(session('error'))
            <div class="alert alert-danger custom-alert">
                <i class="fa-solid fa-circle-exclamation"></i>
                {{ session('error') }}
            </div>
        @endif

        <form action="{{ route('recommendation.process') }}" method="POST" id="recommendationForm">
            @csrf

            {{-- STEP 1: SKIN TYPE --}}
            <div class="recommendation-card">
                <div class="step-header">
                    <span class="step-badge">Step 1</span>
                    <div>
                        <h2>What is your skin type?</h2>
                        <p class="step-desc">Choose one option that best describes your skin condition.</p>
                    </div>
                </div>

                <div class="option-grid grid-skintype">
                    @foreach($skinTypes as $skinType)
                        <label class="option-card {{ old('skin_type') == strtolower($skinType->name) ? 'selected' : '' }}">
                            <input
                                type="radio"
                                name="skin_type"
                                value="{{ strtolower($skinType->name) }}"
                                {{ old('skin_type') == strtolower($skinType->name) ? 'checked' : '' }}
                                required>

                            <span class="option-check">
                                <i class="fa-solid fa-check"></i>
                            </span>

                            @if(!empty($skinType->image))
                                <div class="image-wrapper">
                                    <img
                                        src="{{ asset($skinType->image) }}"
                                        alt="{{ $skinType->name }}"
                                        class="option-image"
                                        loading="lazy">
                                </div>
                            @endif

                            <div class="option-content">
                                <div class="option-title">
                                    {{ ucfirst($skinType->name) }}
                                </div>
                                <div class="option-description">
                                    {{ $skinType->description }}
                                </div>
                            </div>
                        </label>
                    @endforeach
                </div>
            </div>

            {{-- STEP 2: SKIN CONCERNS --}}
            <div class="recommendation-card">
                <div class="step-header">
                    <span class="step-badge">Step 2</span>
                    <div>
                        <h2>What are your skin concerns?</h2>
                        <p class="step-desc">Select one or more concerns you would like to target.</p>
                    </div>
                </div>

                <div class="option-grid grid-concerns">
                    @foreach($skinConcerns as $concern)
                        @php
                            $isSelected = in_array(strtolower($concern->name), (array) old('skin_concern', []));
                        @endphp
                        <label class="option-card {{ $isSelected ? 'selected' : '' }}">
                            <input
                                type="checkbox"
                                name="skin_concern[]"
                                value="{{ strtolower($concern->name) }}"
                                class="concern-checkbox"
                                {{ $isSelected ? 'checked' : '' }}>

                            <span class="option-check">
                                <i class="fa-solid fa-check"></i>
                            </span>

                            @if(!empty($concern->image))
                                <div class="image-wrapper">
                                    <img
                                        src="{{ asset($concern->image) }}"
                                        alt="{{ $concern->name }}"
                                        class="option-image"
                                        loading="lazy">
                                </div>
                            @endif

                            <div class="option-content">
                                <div class="option-title">
                                    {{ ucfirst($concern->name) }}
                                </div>
                                <div class="option-description">
                                    {{ $concern->description }}
                                </div>
                            </div>
                        </label>
                    @endforeach
                </div>
            </div>

            {{-- SUBMIT --}}
            <div class="form-action">
                <button type="submit" class="btn-recommend" id="submitBtn">
                    <span>Get Recommendation</span>
                    <i class="fa-solid fa-arrow-right"></i>
                </button>
            </div>
        </form>

    </div>
</div>

@endsection

@push('scripts')
<script src="{{ asset('js/recommendation.js') }}"></script>
@endpush