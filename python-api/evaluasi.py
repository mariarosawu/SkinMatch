import os
import re
import pandas as pd

CATEGORIES = ["Facewash", "Moisturizer", "Sunscreen"]
TOP_K = 4
COLUMNS = {
    "type": "Skin Type",
    "concern": "Skin Concern",
    "Facewash": "Facewash mana yang pernah dipakai dan cocok dengan Anda",
    "Moisturizer": "Moisturizer mana yang pernah dipakai dan cocok dengan Anda",
    "Sunscreen": "Sunscreen mana yang pernah dipakai dan cocok dengan Anda",
    "active": "Pilih bahan aktif yang disukai, cocok, atau diinginkan",
}

def split_items(text):
    if pd.isna(text):
        return []
    return [x.strip() for x in str(text).split(",") if x.strip()]

def split_actives(text):
    # format jawaban: "Niacinamide: fungsi (Concerns: ...), Zinc PCA: fungsi (...)"
    if pd.isna(text):
        return []
    labels = re.findall(r"(?:^|\), )([^:]+?):", str(text))
    return [re.sub(r"\s*\(.*?\)", "", x).strip() for x in labels]

def metrics(m):
    tp, fp, fn, tn = m["TP"], m["FP"], m["FN"], m["TN"]
    accuracy = (tp + tn) / (tp + tn + fp + fn)
    precision = tp / (tp + fp) if tp + fp else 0
    recall = tp / (tp + fn) if tp + fn else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return {**m, "Accuracy": accuracy, "Precision": precision, "Recall": recall, "F1": f1}

def evaluate(engine, survey_path):
    survey = pd.read_excel(survey_path)
    survey.columns = survey.columns.str.strip()
    products = engine.df
    names = {
        cat: set(products.loc[products["Product_Category"].str.lower() == cat.lower(),
                              "Product_Name"].str.lower())
        for cat in CATEGORIES
    }
    total = {"TP": 0, "FP": 0, "FN": 0, "TN": 0}
    per_cat = {cat: dict(total) for cat in CATEGORIES}

    for _, row in survey.iterrows():
        result = engine.recommend(
            row[COLUMNS["type"]],
            split_items(row[COLUMNS["concern"]]),
            split_actives(row[COLUMNS["active"]]),
        )
        for cat in CATEGORIES:
            recommended = {p["product_name"].lower() for p in result[cat.lower()]}
            relevant = {p.lower() for p in split_items(row[COLUMNS[cat]])} & names[cat]
            tp = len(recommended & relevant)
            fp = len(recommended - relevant)
            fn = len(relevant - recommended)
            tn = len(names[cat]) - tp - fp - fn
            for key, val in zip(["TP", "FP", "FN", "TN"], [tp, fp, fn, tn]):
                per_cat[cat][key] += val
                total[key] += val

    rows = [{"Kategori": cat, **metrics(per_cat[cat])} for cat in CATEGORIES]
    rows.append({"Kategori": "Total", **metrics(total)})
    return pd.DataFrame(rows)

if __name__ == "__main__":
    os.environ["SKINMATCH_TRACE"] = "0"   # matikan log langkah per request
    from recommendation import RecommendationEngine

    engine = RecommendationEngine(top_n=TOP_K)
    table = evaluate(engine, "kuesioner.xlsx")
    print(table.round(4).to_string(index=False))
    table.to_excel("hasil_confusion_matrix.xlsx", index=False)
    print("\nHasil disimpan di hasil_confusion_matrix.xlsx")