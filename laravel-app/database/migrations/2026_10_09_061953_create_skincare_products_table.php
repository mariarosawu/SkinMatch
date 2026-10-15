
<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('skincare_products', function (Blueprint $table) {
            $table->id();
            $table->unsignedInteger('source_no')->unique();
            $table->string('product_category')->nullable();
            $table->string('product_name');
            $table->longText('ingredients')->nullable();
            $table->text('skin_type')->nullable();
            $table->text('skin_concern')->nullable();
            $table->text('active_ingredients')->nullable();
            $table->longText('matched_ingredient_terms')->nullable();
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('skincare_products');
    }
};
