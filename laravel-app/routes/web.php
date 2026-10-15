<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\RecommendationController;

// Home page
Route::get('/', [RecommendationController::class, 'home'])
    ->name('home');

// Get To Know
Route::get('/get-to-know', [RecommendationController::class, 'getToKnow'])
    ->name('getknow');

// Recommendation form
Route::get('/recommendation', [RecommendationController::class, 'index'])
    ->name('recommendation.index');

// Submit form
Route::post('/recommendation', [RecommendationController::class, 'recommend'])
    ->name('recommendation.process');

// About page
Route::get('/about', [RecommendationController::class, 'about'])
    ->name('about');