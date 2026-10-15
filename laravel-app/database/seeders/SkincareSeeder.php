<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use PhpOffice\PhpSpreadsheet\IOFactory;

class SkincareSeeder extends Seeder
{
    public function run(): void
    {
        $filePath = database_path(
            'seeders/files/skincare_dataset_with_actives.xlsx'
        );

        if (!file_exists($filePath)) {
            throw new \RuntimeException(
                "File Excel tidak ditemukan: {$filePath}"
            );
        }

        // Baca file Excel dan ambil sheet pertama.
        $spreadsheet = IOFactory::load($filePath);
        $sheet = $spreadsheet->getActiveSheet();

        $rows = $sheet->toArray(null, true, true, false);

        if (count($rows) < 2) {
            throw new \RuntimeException(
                'File Excel tidak memiliki data produk.'
            );
        }

        // Baris pertama adalah header kolom.
        $headers = array_map(
            fn ($header) => strtolower(trim((string) $header)),
            $rows[0]
        );

        $headerMap = array_flip($headers);

        // Kolom yang wajib tersedia pada file Excel.
        $requiredColumns = [
            'no',
            'product_category',
            'product_name',
            'ingredients',
            'skin_type',
            'skin_concern',
            'active_ingredients',
            'matched_ingredient_terms',
        ];

        foreach ($requiredColumns as $column) {
            if (!array_key_exists($column, $headerMap)) {
                throw new \RuntimeException(
                    "Kolom '{$column}' tidak ditemukan di Excel."
                );
            }
        }

        $batch = [];
        $insertedCount = 0;

        // Lewati baris pertama karena berisi header.
        foreach (array_slice($rows, 1) as $row) {
            $getValue = function (string $column) use (
                $row,
                $headerMap
            ) {
                $value = $row[$headerMap[$column]] ?? null;

                if ($value === null || trim((string) $value) === '') {
                    return null;
                }

                return trim((string) $value);
            };

            $sourceNo = $getValue('no');
            $productName = $getValue('product_name');

            // Lewati baris kosong atau tanpa identitas produk.
            if (
                $sourceNo === null ||
                $productName === null
            ) {
                continue;
            }

            $batch[] = [
                'source_no' => (int) $sourceNo,
                'product_category' => $getValue('product_category'),
                'product_name' => $productName,
                'ingredients' => $getValue('ingredients'),
                'skin_type' => $getValue('skin_type'),
                'skin_concern' => $getValue('skin_concern'),
                'active_ingredients' => $getValue('active_ingredients'),
                'matched_ingredient_terms' =>
                    $getValue('matched_ingredient_terms'),
                'created_at' => now(),
                'updated_at' => now(),
            ];

            // Simpan per 100 baris agar proses lebih efisien.
            if (count($batch) >= 100) {
                DB::table('skincare_products')->upsert(
                    $batch,
                    ['source_no'],
                    [
                        'product_category',
                        'product_name',
                        'ingredients',
                        'skin_type',
                        'skin_concern',
                        'active_ingredients',
                        'matched_ingredient_terms',
                        'updated_at',
                    ]
                );

                $insertedCount += count($batch);
                $batch = [];
            }
        }

        // Simpan sisa data yang belum mencapai 100 baris.
        if (!empty($batch)) {
            DB::table('skincare_products')->upsert(
                $batch,
                ['source_no'],
                [
                    'product_category',
                    'product_name',
                    'ingredients',
                    'skin_type',
                    'skin_concern',
                    'active_ingredients',
                    'matched_ingredient_terms',
                    'updated_at',
                ]
            );

            $insertedCount += count($batch);
        }

        $spreadsheet->disconnectWorksheets();
        unset($spreadsheet);

        $this->command->info(
            "Proses seeder selesai. {$insertedCount} baris diproses."
        );
    }
}
