<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('skincare_products', function (Blueprint $table) {
            $table->dropColumn('matched_ingredient_terms');
        });
    }

    public function down(): void
    {
        Schema::table('skincare_products', function (Blueprint $table) {
            $table->text('matched_ingredient_terms')->nullable();
        });
    }
};