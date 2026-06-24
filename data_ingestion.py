import pandas as pd
import os

DATA_FOLDER = "data/raw"

# Get all CSV files
csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files\n")

for file in csv_files:

    file_path = os.path.join(DATA_FOLDER, file)

    print("=" * 80)
    print(f"FILE: {file}")
    print("=" * 80)

    try:
        df = pd.read_csv(file_path)

        # Shape
        print("\nShape:")
        print(df.shape)

        # Data Types
        print("\nData Types:")
        print(df.dtypes)

        # First 5 Rows
        print("\nFirst 5 Rows:")
        print(df.head())

        # Additional quality checks
        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

    except Exception as e:
        print(f"Error reading {file}: {e}")

    print("\n")