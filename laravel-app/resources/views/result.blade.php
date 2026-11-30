@extends('layouts.app')

@section('title', 'Recommendation Result')

@push('styles')
<link rel="stylesheet" href="{{ asset('css/result.css') }}">
<style>
    .result-category { margin-top: 32px; }
    .result-category > h2 { margin-bottom: 14px; }
    .product-card .rank { font-weight: 700; opacity: 0.6; }
    .product-card p { margin: 4px 0; }
    .similarity-list { list-style: none; padding: 0; margin: 14px 0 0; }
    .similarity-list li {
        display: grid;
        grid-template-columns: 1fr 90px 52px;
        align-items: center;
        gap: 8px;
        font-size: 0.88rem;
        margin-bottom: 6px;
    }
    .similarity-list .bar { height: 8px; background: #eee; border-radius: 99px; overflow: hidden; }
    .similarity-list .bar > span { display: block; height: 100%; background: var(--product-border, #999); }
    .similarity-list li > span:last-child { text-align: right; font-variant-numeric: tabular-nums; }
    .note { margin-top: 24px; font-style: italic; opacity: 0.8; }
</style>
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

        {{-- PRODUCTS: Top-N per category, similarity shown per attribute (no average) --}}
        @php
            $labels = ['facewash' => 'Facewash', 'moisturizer' => 'Moisturizer', 'sunscreen' => 'Sunscreen'];
            $simLabels = [
                'skin_type' => 'Kecocokan jenis kulit',
                'skin_concern' => 'Kecocokan masalah kulit',
                'active_ingredients' => 'Kecocokan kandungan aktif',
            ];
            $summary = $summary ?? [];
        @endphp

        @foreach ($labels as $key => $title)
            <section class="result-category">
                <h2>{{ $title }}</h2>

                <div class="result-grid">
                    @forelse ((array) ($data[$key] ?? []) as $product)
                        <article
                            class="product-card"
                            style="--product-border: {{ $skinTypeBorder }}; border-color: {{ $skinTypeBorder }};">
                            <span class="rank">#{{ $product['rank'] ?? $loop->iteration }}</span>
                            <h3>{{ $product['product_name'] ?? 'Unnamed Product' }}</h3>
                            <p><strong>Kandungan aktif:</strong> {{ $product['active_ingredients'] ?: '-' }}</p>
                            <p><strong>Jenis kulit:</strong> {{ $product['skin_type'] ?? '-' }}</p>
                            <p><strong>Masalah kulit:</strong> {{ $product['skin_concern'] ?? '-' }}</p>

                            <ul class="similarity-list">
                                @foreach ((array) ($product['similarity'] ?? []) as $attr => $value)
                                    @php $pct = max(0, min(100, (float) $value * 100)); @endphp
                                    <li>
                                        <span>{{ $simLabels[$attr] ?? $attr }}</span>
                                        <span class="bar"><span style="width: {{ $pct }}%"></span></span>
                                        <span>{{ number_format($pct, 1) }}%</span>
                                    </li>
                                @endforeach
                            </ul>
                        </article>
                    @empty
                        <p>Tidak ada produk {{ strtolower($title) }} yang cocok dengan jenis kulit Anda.</p>
                    @endforelse
                </div>
            </section>
        @endforeach

        @if (empty($summary['active_selected']))
            <p class="note">Anda tidak memilih kandungan aktif, sehingga urutan rekomendasi ditentukan oleh kecocokan masalah kulit.</p>
        @endif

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