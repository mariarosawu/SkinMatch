"""
preprocessing.py
Mengambil data produk dari MySQL dan mengubah atribut produk serta input
pengguna menjadi token kanonik:
    type_<jenis_kulit>, concern_<masalah_kulit>, active_<kandungan_aktif>

Kolom ingredients tidak lagi digunakan.
"""
import os
import re
from pathlib import Path

import pandas as pd
import pymysql
from dotenv import load_dotenv

from query_config import (
    SKIN_TYPE_SYNONYMS,
    SKIN_CONCERN_SYNONYMS,
    ACTIVE_INGREDIENTS,
    ACTIVE_ALIASES,
    ALL_SKIN_TYPES,
    IGNORED_ACTIVE_INGREDIENTS,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]
LARAVEL_ENV = PROJECT_ROOT / "laravel-app" / ".env"
load_dotenv(LARAVEL_ENV)

SEPARATOR = re.compile(r"[,;/|&+\n]|\band\b")
CONCENTRATION = re.compile(r"\d+(?:[.,]\d+)?\s*%")
ALL_CONCERNS = re.compile(r"\ball skin concerns?\b")


# ------------------------------------------------------------------
# Fungsi bantu teks
# ------------------------------------------------------------------
def normalize_phrase(text):
    """Huruf kecil, hapus persen konsentrasi dan simbol."""
    text = str(text).lower()
    text = CONCENTRATION.sub(" ", text)
    text = re.sub(r"[^a-z0-9]+", " ", text)
    return text.strip()


def split_values(text):
    """Pecah teks berdasarkan pemisah, lalu normalisasi tiap bagian."""
    if text is None or (isinstance(text, float) and pd.isna(text)):
        return []
    parts = [normalize_phrase(p) for p in SEPARATOR.split(str(text))]
    return [p for p in parts if p]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text).strip("_")


def as_list(value):
    return [value] if isinstance(value, str) else list(value or [])


class PhraseMatcher:
    """Mencocokkan frasa ke nama kanonik (frasa terpanjang didahulukan)."""

    def __init__(self, mapping):
        self.exact = dict(mapping)
        self.ordered = sorted(self.exact.items(), key=lambda i: len(i[0]), reverse=True)

    def match_one(self, phrase):
        if phrase in self.exact:
            return self.exact[phrase]
        padded = f" {phrase} "
        for key, canonical in self.ordered:
            if f" {key} " in padded:
                return canonical
        return None

    def match_all(self, phrase):
        padded = f" {phrase} "
        found = []
        for key, canonical in self.ordered:
            if f" {key} " in padded and canonical not in found:
                found.append(canonical)
        return found


def build_synonym_map(synonyms):
    mapping = {}
    for key in synonyms:
        mapping[normalize_phrase(key)] = normalize_phrase(key)
    for key, values in synonyms.items():
        for value in as_list(values):
            mapping.setdefault(normalize_phrase(value), normalize_phrase(key))
    return mapping


# ------------------------------------------------------------------
# Preprocessor
# ------------------------------------------------------------------
class Preprocessor:
    def __init__(self):
        self.type_matcher = PhraseMatcher(build_synonym_map(SKIN_TYPE_SYNONYMS))
        self.concern_matcher = PhraseMatcher(build_synonym_map(SKIN_CONCERN_SYNONYMS))

        active_map = {}
        for canonical, aliases in ACTIVE_ALIASES.items():
            canonical = normalize_phrase(canonical)
            active_map[canonical] = canonical
            for alias in as_list(aliases):
                active_map.setdefault(normalize_phrase(alias), canonical)
        for actives in ACTIVE_INGREDIENTS.values():
            for active in actives:
                active_map.setdefault(normalize_phrase(active), normalize_phrase(active))
        self.active_matcher = PhraseMatcher(active_map)

        self.known_actives = set(active_map.values())
        self.ignored_actives = {normalize_phrase(x) for x in IGNORED_ACTIVE_INGREDIENTS}

        # Kosakata terkunci (urutan kolom vektor)
        self.type_vocab = [f"type_{slug(normalize_phrase(k))}" for k in SKIN_TYPE_SYNONYMS]
        self.concern_vocab = [f"concern_{slug(normalize_phrase(k))}" for k in SKIN_CONCERN_SYNONYMS]
        self.all_concerns = [normalize_phrase(k) for k in SKIN_CONCERN_SYNONYMS]

    # ---------- pengambilan data ----------
    def load_data(self):
        required_env = ["DB_HOST", "DB_DATABASE", "DB_USERNAME"]
        missing_env = [key for key in required_env if not os.getenv(key)]
        if missing_env:
            raise RuntimeError(
                "Missing database configuration in Laravel .env: " + ", ".join(missing_env)
            )
        connection = pymysql.connect(
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3308")),
            user=os.getenv("DB_USERNAME"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_DATABASE"),
            charset="utf8mb4",
            cursorclass=pymysql.cursors.DictCursor,
        )
        query = """
            SELECT
                id AS Id,
                source_no AS No,
                product_category AS Product_Category,
                product_name AS Product_Name,
                skin_type AS Skin_Type,
                skin_concern AS Skin_Concern,
                active_ingredients AS Active_Ingredients
            FROM skincare_products
            ORDER BY id
        """
        try:
            with connection.cursor() as cursor:
                cursor.execute(query)
                rows = cursor.fetchall()
        finally:
            connection.close()
        if not rows:
            raise RuntimeError("Tabel skincare_products kosong.")
        return self.prepare_dataframe(pd.DataFrame(rows))

    def prepare_dataframe(self, df):
        for col in ["Skin_Type", "Skin_Concern", "Active_Ingredients"]:
            df[col] = df[col].fillna("")
        df["Product_Category"] = df["Product_Category"].fillna("").astype(str).str.strip()
        df["type_tokens"] = df["Skin_Type"].apply(self.type_tokens)
        df["concern_tokens"] = df["Skin_Concern"].apply(self.concern_tokens)
        df["active_tokens"] = df["Active_Ingredients"].apply(self.active_tokens)
        return df.reset_index(drop=True)

    # ---------- token jenis kulit ----------
    def type_tokens(self, text):
        phrase = normalize_phrase(text)
        if not phrase:
            return []
        if re.search(r"\ball\b", phrase):
            types = [normalize_phrase(t) for t in ALL_SKIN_TYPES]
        else:
            types = self.type_matcher.match_all(phrase)
        return list(dict.fromkeys(f"type_{slug(t)}" for t in types))

    # ---------- token masalah kulit ----------
    def canonical_concern(self, text):
        phrase = normalize_phrase(text)
        return self.concern_matcher.match_one(phrase) or phrase

    def concern_tokens(self, text):
        main, _, excluded = str(text).lower().partition("except")
        excluded = set(self.concern_matcher.match_all(normalize_phrase(excluded))) if excluded else set()
        tokens = []
        for value in split_values(main):
            names = self.all_concerns if ALL_CONCERNS.search(value) else [self.canonical_concern(value)]
            tokens += [f"concern_{slug(n)}" for n in names if n not in excluded]
        # hanya 20 masalah kulit resmi yang masuk vektor
        return [t for t in dict.fromkeys(tokens) if t in self.concern_vocab]

    # ---------- token kandungan aktif ----------
    def canonical_active(self, text):
        phrase = normalize_phrase(text)
        return self.active_matcher.match_one(phrase) or phrase

    def active_tokens(self, text):
        tokens = []
        for value in split_values(text):
            if value in self.ignored_actives:
                continue
            canonical = self.canonical_active(value)
            if canonical in self.known_actives and canonical not in self.ignored_actives:
                tokens.append(f"active_{slug(canonical)}")
        return list(dict.fromkeys(tokens))

    # ---------- input pengguna ----------
    def user_tokens(self, skin_type, skin_concerns, active_ingredients):
        concerns = []
        for item in as_list(skin_concerns):
            concerns += split_values(item)
        actives = []
        for item in as_list(active_ingredients):
            actives += split_values(item)
        return {
            "type": self.type_tokens(skin_type),
            "concern": [t for t in dict.fromkeys(
                f"concern_{slug(self.canonical_concern(c))}" for c in concerns
            ) if t in self.concern_vocab],
            "active": self.active_tokens(", ".join(actives)),
        }
