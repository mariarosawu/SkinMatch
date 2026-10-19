@extends('layouts.app')

@section('title', 'About - SkinMatch')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/about.css') }}">
@endpush

@section('content')

<div class="about-page">
    <div class="about-container">

        {{-- HERO --}}
        <div class="about-hero">
            <span class="about-tag">About SkinMatch</span>
            <h1>The Story Behind SkinMatch</h1>
            <p>
                A final-year thesis project that brings AI-powered
                skincare recommendations to life.
            </p>
        </div>

        {{-- BACKGROUND --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-graduation-cap"></i>
            </div>
            <h2>Background</h2>
            <p>
                SkinMatch was developed by
                <strong>Maria Rosa Wahyuning Utami</strong>
                as a thesis project (<em>Tugas Akhir</em>) to fulfill
                the requirements for a Bachelor's degree (S1) at
                <strong>Telkom University Surabaya</strong>, under the supervision
                of <strong>Bapak Daud Muhajir, S.Kom., M.Kom.</strong>
                and <strong>Ibu Affifah Mutiara Pertiwi, S.Kom., M.Cs.</strong>
            </p>

            <p>
                The skincare industry offers thousands of products, making it
                overwhelming for individuals to find products that truly match
                their unique skin profiles. Generic recommendations often fail
                to account for individual combinations of skin types and concerns,
                potentially resulting in unsuitable skincare routines and wasted resources.
            </p>

        </section>

        {{-- OBJECTIVE --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-bullseye"></i>
            </div>
            <h2>Objective</h2>
            <p>
                To design and build a web-based skincare recommendation system
                that provides personalized product suggestions based on each user's
                skin type and skin concerns. The system recommends three essential
                product categories: <strong>Facewash</strong>, <strong>Moisturizer</strong>,
                and <strong>Sunscreen</strong> — tailored to the user's individual profile.
            </p>
        </section>

        {{-- METHOD --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-brain"></i>
            </div>
            <h2>Method: Content-Based Filtering</h2>
            <p>
                SkinMatch uses <strong>Content-Based Filtering</strong> to match user input
                with products from a curated dataset. The similarity between user preferences
                and product attributes is calculated using two key techniques:
            </p>

            <div class="method-cards">
                <div class="method-card">
                    <h3>TF-IDF</h3>
                    <p class="method-full">Term Frequency &mdash; Inverse Document Frequency</p>
                    <p>
                        TF-IDF converts text data (product ingredients, skin type, skin concern)
                        into numerical vectors. It weighs each term by how frequently it appears
                        in a product (TF) and how rare it is across the entire dataset (IDF),
                        highlighting the most distinctive features of each product.
                    </p>
                    <div class="formula-box">
                        <code>TF-IDF(t, d) = TF(t, d) &times; IDF(t)</code>
                    </div>
                </div>

                <div class="method-card">
                    <h3>Cosine Similarity</h3>
                    <p class="method-full">Measuring Vector Similarity</p>
                    <p>
                        After vectorization, Cosine Similarity measures the angle between the
                        user's query vector and each product vector. A score closer to 1 indicates
                        higher similarity. The products with the highest scores in each category
                        are recommended to the user.
                    </p>
                    <div class="formula-box">
                        <code>cos(&theta;) = (A &middot; B) / (||A|| &times; ||B||)</code>
                    </div>
                </div>
            </div>
        </section>

                {{-- DATASET AND IMAGE SOURCES --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-database"></i>
            </div>
            <h2>Dataset and Image Sources</h2>

            <p>
                The skincare product dataset used in SkinMatch was manually
                collected from <strong>Sociolla</strong> and
                <strong>Guardian Indonesia</strong>. Product information was
                gathered from their websites and compiled into a structured
                dataset containing product names, ingredients, skin types,
                and skin concerns to support the recommendation process.
            </p>

            <p>
                The illustrative images used to represent skin types and skin
                concerns on the website were obtained from internet sources.
                These images serve as visual references to help users better
                understand the skin types and concerns presented by SkinMatch.
            </p>
        </section>

        {{-- SYSTEM EVALUATION --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-clipboard-check"></i>
            </div>
            <h2>System Evaluation</h2>

            <p>
                SkinMatch was evaluated by an expert to assess the
                suitability of the system's recommendations and its
                implementation. The evaluation was conducted as part of
                the thesis research to support the assessment of the
                system's functionality and recommendation results.
            </p>

            <p>
                In addition to expert evaluation, black-box testing was
                performed to verify that the system's features function
                according to the specified requirements.
            </p>
        </section>
        
        {{-- FLOW --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-diagram-project"></i>
            </div>
            <h2>How the System Works</h2>

            <div class="flow-steps">
                <div class="flow-step">
                    <div class="flow-num">1</div>
                    <div>
                        <h4>User Input</h4>
                        <p>The user selects their skin type and skin concerns from the form.</p>
                    </div>
                </div>

                <div class="flow-step">
                    <div class="flow-num">2</div>
                    <div>
                        <h4>Query Expansion</h4>
                        <p>Synonyms and active ingredients related to the input are added to enrich the query.</p>
                    </div>
                </div>

                <div class="flow-step">
                    <div class="flow-num">3</div>
                    <div>
                        <h4>TF-IDF Vectorization</h4>
                        <p>Both the query and all products are converted into TF-IDF feature vectors.</p>
                    </div>
                </div>

                <div class="flow-step">
                    <div class="flow-num">4</div>
                    <div>
                        <h4>Cosine Similarity</h4>
                        <p>The similarity between the query and every product is computed.</p>
                    </div>
                </div>

                <div class="flow-step">
                    <div class="flow-num">5</div>
                    <div>
                        <h4>Recommendation</h4>
                        <p>The top product per category (Facewash, Moisturizer, Sunscreen) is returned with its match score.</p>
                    </div>
                </div>
            </div>
        </section>

        {{-- TECH STACK --}}
        <section class="about-block">
            <div class="about-block-icon">
                <i class="fa-solid fa-code"></i>
            </div>
            <h2>Technology Stack</h2>

            <div class="tech-grid">
                <div class="tech-item">
                    <strong>Frontend</strong>
                    <span>Laravel Blade, Bootstrap, CSS3</span>
                </div>
                <div class="tech-item">
                    <strong>Backend</strong>
                    <span>Laravel 11 (PHP)</span>
                </div>
                <div class="tech-item">
                    <strong>AI Server</strong>
                    <span>FastAPI (Python)</span>
                </div>
                <div class="tech-item">
                    <strong>Algorithm</strong>
                    <span>TF-IDF + Cosine Similarity (scikit-learn)</span>
                </div>
            </div>
        </section>

    </div>
</div>

@endsection
