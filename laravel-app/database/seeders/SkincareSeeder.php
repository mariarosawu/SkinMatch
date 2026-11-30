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
            'seeders/files/skincare_dataset_new.xlsx'
        );

        if (!file_exists($filePath)) {
            throw new \RuntimeException(
                "File Excel tidak ditemukan: {$filePath}"
            );
        }

        // Read the Excel file and select the first sheet.
        $spreadsheet = IOFactory::load($filePath);
        $sheet = $spreadsheet->getActiveSheet();

        $rows = $sheet->toArray(null, true, true, false);

        if (count($rows) < 2) {
            throw new \RuntimeException(
                'File Excel tidak memiliki data produk.'
            );
        }

        // The first row contains column headers.
        $headers = array_map(
            fn ($header) => strtolower(trim((string) $header)),
            $rows[0]
        );

        $headerMap = array_flip($headers);

        // Required columns in the Excel file.
        $requiredColumns = [
            'no',
            'product_category',
            'product_name',
            'ingredients',
            'skin_type',
            'skin_concern',
            'active_ingredients',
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

        // Skip the first row because it contains column headers.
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

            // Skip empty rows or rows without a product name.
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
                'created_at' => now(),
                'updated_at' => now(),
            ];

            // Process data in batches of 100 rows.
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
                        'updated_at',
                    ]
                );

                $insertedCount += count($batch);
                $batch = [];
            }
        }

        // Save the remaining rows.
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