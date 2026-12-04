
import pandas as pd
from pathlib import Path

# Location of banking data
DATA_FOLDER = Path("data/source")

# Files to inspect
files = [
    "customers.csv",
    "accounts.csv",
    "transactions.csv",
    "cards.csv",
    "loans.csv",
    "merchants.csv",
    "subscriptions.csv",
]

for filename in files:

    file_path = DATA_FOLDER / filename

    print("\n" + "=" * 50)
    print(f"INSPECTING: {filename}")
    print("=" * 50)

    if not file_path.exists():
        print("File not found!")
        continue

    df = pd.read_csv(file_path)

    # Total number of records
    print("Total records:", len(df))

    # Column names
    print("Columns:", list(df.columns))

    # Missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate records:", df.duplicated().sum())

    # First five records
    print("\nSample records:")
    print(df.head())
