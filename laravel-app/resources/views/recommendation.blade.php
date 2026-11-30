@extends('layouts.app')

@section('title', 'Recommendation - SkinMatch')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/recommendation.css') }}">
<style>
    /* Form validation notifications (can be moved to recommendation.css) */
    [hidden] { display: none !important; }

    .form-alert,
    .field-error {
        display: flex;
        align-items: flex-start;
        gap: 10px;
        border-radius: 12px;
        background: #fdecec;
        color: #b42318;
        border: 1px solid #f7c1bd;
        font-weight: 500;
        line-height: 1.45;
    }

    .form-alert {
        margin: 0 0 20px;
        padding: 14px 18px;
    }

    .form-alert ul {
        margin: 4px 0 0;
        padding-left: 18px;
        font-weight: 400;
    }

    .field-error {
        margin: 0 0 16px;
        padding: 10px 14px;
        font-size: 0.92rem;
    }

    .recommendation-card.has-error {
        outline: 2px solid #f04438;
        outline-offset: 3px;
        animation: card-nudge 0.3s ease-in-out;
    }

    /* Optional active ingredient picker */
    .form-group { margin-top: 28px; }
    .form-label { display: block; font-weight: 600; margin-bottom: 4px; }
    .form-label small { font-weight: 400; opacity: 0.7; }
    .form-help { margin: 0 0 12px; font-size: 0.92rem; opacity: 0.85; }
    .checkbox-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
        gap: 10px;
    }
    .checkbox-item {
        display: flex;
        align-items: center;
        gap: 8px;
        padding: 10px 12px;
        border: 1px solid #e4e4e7;
        border-radius: 10px;
        cursor: pointer;
    }
    .checkbox-item:has(input:checked) { border-color: currentColor; font-weight: 600; }

    @keyframes card-nudge {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-6px); }
        75% { transform: translateX(6px); }
    }

    @media (prefers-reduced-motion: reduce) {
        .recommendation-card.has-error { animation: none; }
    }
</style>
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

        @if(session('error') || $errors->has('api'))
            <div class="alert alert-danger custom-alert">
                <i class="fa-solid fa-circle-exclamation"></i>
                {{ $errors->first('api') ?: session('error') }}
            </div>
        @endif

        {{-- VALIDATION ALERT (filled by the server or by JavaScript) --}}
        <div
            class="form-alert"
            id="formValidationAlert"
            role="alert"
            tabindex="-1"
            @if(!$errors->has('skin_type') && !$errors->has('skin_concern')) hidden @endif>
            <i class="fa-solid fa-circle-exclamation"></i>
            <div>
                <div>Complete the form before getting your recommendation:</div>
                <ul id="formValidationList">
                    @if($errors->has('skin_type'))
                        <li>{{ $errors->first('skin_type') }}</li>
                    @endif
                    @if($errors->has('skin_concern'))
                        <li>{{ $errors->first('skin_concern') }}</li>
                    @endif
                </ul>
            </div>
        </div>

        <form action="{{ route('recommendation.process') }}" method="POST" id="recommendationForm" novalidate>
            @csrf

            {{-- STEP 1: SKIN TYPE --}}
            <div class="recommendation-card {{ $errors->has('skin_type') ? 'has-error' : '' }}" id="skinTypeCard">
                <div class="step-header">
                    <span class="step-badge">Step 1</span>
                    <div>
                        <h2>What is your skin type?</h2>
                        <p class="step-desc">Choose one option that best describes your skin condition.</p>
                    </div>
                </div>

                <div
                    class="field-error"
                    id="skinTypeError"
                    @if(!$errors->has('skin_type')) hidden @endif>
                    <i class="fa-solid fa-circle-exclamation"></i>
                    <span>Select your skin type to continue.</span>
                </div>

                <div class="option-grid grid-skintype">
                    @foreach($skinTypes as $skinType)
                        <label class="option-card {{ old('skin_type') == strtolower($skinType->name) ? 'selected' : '' }}">
                            <input
                                type="radio"
                                name="skin_type"
                                value="{{ strtolower($skinType->name) }}"
                                {{ old('skin_type') == strtolower($skinType->name) ? 'checked' : '' }}>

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
            <div class="recommendation-card {{ $errors->has('skin_concern') ? 'has-error' : '' }}" id="skinConcernCard">
                <div class="step-header">
                    <span class="step-badge">Step 2</span>
                    <div>
                        <h2>What are your skin concerns?</h2>
                        <p class="step-desc">Select one or more concerns you would like to target.</p>
                    </div>
                </div>

                <div
                    class="field-error"
                    id="skinConcernError"
                    @if(!$errors->has('skin_concern')) hidden @endif>
                    <i class="fa-solid fa-circle-exclamation"></i>
                    <span>Select at least one skin concern to continue.</span>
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

                {{-- OPTIONAL: PREFERRED ACTIVE INGREDIENTS --}}
                @php
                    $activeOptions = array_map(
                        fn ($item) => $item['label'],
                        config('active_ingredients', [])
                    );
                    $selectedActives = (array) old('active_ingredients', []);
                @endphp

                <div class="form-group">
                    <label class="form-label">Kandungan aktif yang diinginkan </label>
                    <p class="form-help">
                        Belum tahu fungsinya?
                        <a href="{{ route('getknow') }}#kandungan-aktif" target="_blank">Lihat penjelasan kandungan aktif</a>.
                    </p>
                    <div class="checkbox-grid">
                        @foreach ($activeOptions as $value => $label)
                            <label class="checkbox-item">
                                <input type="checkbox" name="active_ingredients[]" value="{{ $value }}"
                                       {{ in_array($value, $selectedActives) ? 'checked' : '' }}>
                                {{ $label }}
                            </label>
                        @endforeach
                    </div>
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