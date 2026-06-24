import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

folder = "data/raw"

files = [f for f in os.listdir(folder) if f.endswith(".csv")]

all_data = []

for file in files:
    path = os.path.join(folder, file)
    df = pd.read_csv(path)

    # standardize columns
    df.columns = [c.lower() for c in df.columns]

    # date fix (important)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce", dayfirst=True)

    # NAV conversion
    if "nav" in df.columns:
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

    # scheme name from file
    df["scheme"] = file.replace(".csv", "").replace("_", " ")

    all_data.append(df)

# combine all schemes
nav = pd.concat(all_data, ignore_index=True)

# clean data
nav = nav.dropna(subset=["date", "nav"])
nav = nav[nav["nav"] > 0]

nav = nav.sort_values(["scheme", "date"])

# save
nav.to_csv("data/processed/nav_history_clean.csv", index=False)

print("NAV cleaning complete ✔")