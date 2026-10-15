import pandas as pd
import re


class DataPreprocessor:

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    # ======================================================
    # Load Dataset
    # ======================================================

    def load_data(self):

        self.df = pd.read_excel(self.file_path)

        required_columns = [
            "Ingredients",
            "Skin_Type",
            "Skin_Concern"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in self.df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Kolom dataset tidak ditemukan: {missing_columns}"
            )

        return self.df

    # ======================================================
    # Cleaning
    # ======================================================

    def clean_text(self, text):

        if pd.isna(text):
            return ""

        text = str(text).lower()

        # Pertahankan huruf, angka, spasi, dan tanda hubung.
        text = re.sub(r"[^a-z0-9\s-]", " ", text)

        # Rapikan spasi berlebih.
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # ======================================================
    # Tokenization
    # ======================================================

    def tokenize(self, text):

        if not text:
            return []

        return text.split()

    # ======================================================
    # Process Column
    # ======================================================

    def process_column(self, series):

        return (
            series.fillna("")
                  .apply(self.clean_text)
                  .apply(self.tokenize)
                  .apply(lambda tokens: " ".join(tokens))
        )

    # ======================================================
    # Preprocessing
    # ======================================================

    def preprocess(self):

        self.load_data()

        columns = [
            "Ingredients",
            "Skin_Type",
            "Skin_Concern"
        ]

        # Bersihkan fitur yang digunakan dalam pencarian.
        for col in columns:
            self.df[col] = self.process_column(
                self.df[col]
            )

        # Gabungkan fitur produk menjadi satu representasi teks.
        self.df["combined_features"] = (
            self.df["Skin_Type"]
            + " "
            + self.df["Skin_Concern"]
            + " "
            + self.df["Ingredients"]
        ).str.strip()

        return self.df