
import pandas as pd
from pathlib import Path

# Location of banking data
DATA_FOLDER = Path("data/source")

# Dataset and business key mapping
files = {
    "customers.csv": "customer_id",
    "accounts.csv": "account_id",
    "transactions.csv": "transaction_id",
    "cards.csv": "card_id",
    "loans.csv": "loan_id",
    "merchants.csv": "merchant_id",
    "subscriptions.csv": "subscription_id",
}

for filename, business_key in files.items():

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

    # Duplicate complete records
    print("\nDuplicate records:", df.duplicated().sum())

    # Business key validation
    if business_key in df.columns:

        duplicates = df[
            df[business_key].duplicated(keep=False)
        ]

        print(
            f"Duplicate {business_key}:",
            len(duplicates)
        )

        if not duplicates.empty:
            print(duplicates[[business_key]])

    else:
        print(f"WARNING: {business_key} column not found!")

    # First five records
    print("\nSample records:")
    print(df.head())
