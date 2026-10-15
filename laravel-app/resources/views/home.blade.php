@extends('layouts.app')

@section('title', 'SkinMatch — Find What Your Skin Truly Needs')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/home.css') }}">
@endpush

@section('content')

{{-- HERO --}}
<section class="hero-section">
    <div class="hero-content">
        <span class="hero-badge">Personalized Skincare</span>
        <h1>Find What Your Skin <span class="text-gradient">Truly Needs</span></h1>
        <p class="hero-desc">
            Smart skincare recommendations powered by AI.
            Tell us about your skin, and we'll match you
            with the right products.
        </p>
        <div class="hero-actions">
            <a href="{{ route('recommendation.index') }}" class="btn-primary">
                <i class="fa-solid fa-wand-magic-sparkles"></i>
                Get My Recommendation
            </a>
            <a href="{{ route('getknow') }}" class="btn-outline">
                Learn About Your Skin
            </a>
        </div>
    </div>

    {{-- Animated decoration --}}
    <div class="hero-deco">
        <div class="deco-ring ring-1"></div>
        <div class="deco-ring ring-2"></div>
        <div class="deco-ring ring-3"></div>
        <div class="deco-dot dot-1"></div>
        <div class="deco-dot dot-2"></div>
        <div class="deco-dot dot-3"></div>
    </div>
</section>

{{-- HOW IT WORKS --}}
<section class="steps-section">
    <h2>How It Works</h2>
    <p class="section-sub">Three simple steps to your personalized skincare routine.</p>

    <div class="steps-grid">
        <div class="step-card">
            <div class="step-number">1</div>
            <div class="step-icon"><i class="fa-solid fa-hand-pointer"></i></div>
            <h3>Select Your Skin Type</h3>
            <p>Choose the skin type that best describes your skin condition.</p>
        </div>

        <div class="step-card">
            <div class="step-number">2</div>
            <div class="step-icon"><i class="fa-solid fa-list-check"></i></div>
            <h3>Pick Your Concerns</h3>
            <p>Select one or more skin concerns you want to address.</p>
        </div>

        <div class="step-card">
            <div class="step-number">3</div>
            <div class="step-icon"><i class="fa-solid fa-flask-vial"></i></div>
            <h3>Get Recommendations</h3>
            <p>Receive personalized product recommendations matched to your profile.</p>
        </div>
    </div>
</section>

{{-- CATEGORIES --}}
<section class="categories-section">
    <h2>What We Recommend</h2>
    <p class="section-sub">Products across three essential skincare categories.</p>

    <div class="cat-grid">
        <div class="cat-card">
            <div class="cat-icon"><i class="fa-solid fa-droplet"></i></div>
            <h3>Facewash</h3>
            <p>Gentle cleansers suited for your skin type to remove impurities.</p>
        </div>

        <div class="cat-card">
            <div class="cat-icon"><i class="fa-solid fa-hand-holding-droplet"></i></div>
            <h3>Moisturizer</h3>
            <p>Hydrating formulas that keep your skin barrier healthy and nourished.</p>
        </div>

        <div class="cat-card">
            <div class="cat-icon"><i class="fa-solid fa-sun"></i></div>
            <h3>Sunscreen</h3>
            <p>UV protection to shield your skin from sun damage and premature aging.</p>
        </div>
    </div>
</section>

{{-- CTA --}}
<section class="cta-section">
    <div class="cta-box">
        <h2>Ready to Find Your Match?</h2>
        <p>It only takes a minute to get personalized skincare recommendations.</p>
        <a href="{{ route('recommendation.index') }}" class="btn-primary">
            <i class="fa-solid fa-arrow-right"></i>
            Start Now
        </a>
    </div>
</section>

@endsection