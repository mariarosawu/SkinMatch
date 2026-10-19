
import os
import re
from pathlib import Path

import pandas as pd
import pymysql
from dotenv import load_dotenv


# Load the Laravel database configuration.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
LARAVEL_ENV = PROJECT_ROOT / "laravel-app" / ".env"

load_dotenv(LARAVEL_ENV)


class DataPreprocessor:

    def __init__(self):
        self.df = None

    # Load skincare products from MySQL.
    def load_data(self):

        required_env = [
            "DB_HOST",
            "DB_DATABASE",
            "DB_USERNAME",
        ]

        missing_env = [
            key for key in required_env
            if not os.getenv(key)
        ]

        if missing_env:
            raise RuntimeError(
                "Missing database configuration in Laravel .env: "
                + ", ".join(missing_env)
            )

        connection = pymysql.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USERNAME"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_DATABASE"),
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
        )

        query = """
            SELECT
                source_no AS No,
                product_category AS Product_Category,
                product_name AS Product_Name,
                ingredients AS Ingredients,
                skin_type AS Skin_Type,
                skin_concern AS Skin_Concern,
                active_ingredients AS Active_Ingredients
            FROM skincare_products
            ORDER BY source_no
        """

        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()

            self.df = pd.DataFrame(rows)

        finally:
            connection.close()

        if self.df.empty:
            raise ValueError(
                "No skincare products found in MySQL table "
                "'skincare_products'. Run SkincareSeeder first."
            )

        required_columns = [
            "Ingredients",
            "Skin_Type",
            "Skin_Concern",
            "Product_Name",
            "Product_Category",
        ]

        missing_columns = [
            column for column in required_columns
            if column not in self.df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Required database columns are missing: "
                f"{missing_columns}"
            )

        print(
            f"Loaded {len(self.df)} skincare products from MySQL."
        )

        return self.df

    # Normalize text before tokenization.
    def clean_text(self, text):

        if pd.isna(text):
            return ""

        text = str(text).lower()
        text = re.sub(r"[^a-z0-9\s-]", " ", text)
        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # Split normalized text into tokens.
    def tokenize(self, text):

        if not text:
            return []

        return text.split()

    # Clean and tokenize a dataset column.
    def process_column(self, series):

        return (
            series.fillna("")
            .apply(self.clean_text)
            .apply(self.tokenize)
            .apply(lambda tokens: " ".join(tokens))
        )

    # Prepare text features for recommendation.
    def preprocess(self):

        self.load_data()

        columns = [
            "Ingredients",
            "Skin_Type",
            "Skin_Concern",
            "Active_Ingredients",
        ]

        for column in columns:
            self.df[column] = self.process_column(
                self.df[column]
            )

        self.df["combined_features"] = (
            self.df["Skin_Type"] + " " +
            self.df["Skin_Concern"] + " " +
            self.df["Ingredients"] + " " +
            self.df["Active_Ingredients"]
        ).str.strip()

        return self.df