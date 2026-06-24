from sqlalchemy import create_engine
import pandas as pd
import os

engine = create_engine("sqlite:///bluestock_mf.db")

nav_path = "data/processed/nav_history_clean.csv"

if os.path.exists(nav_path):
    nav = pd.read_csv(nav_path)
    nav.to_sql("fact_nav", engine, if_exists="replace", index=False)
    print("fact_nav loaded ✔")
else:
    print("NAV file missing ❌ run cleaning first")

print("SQLite ready 🚀")