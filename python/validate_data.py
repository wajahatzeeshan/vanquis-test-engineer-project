
import pandas as pd
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = PROJECT_ROOT / "data" / "source"


# Dataset configuration
DATASETS = {
    "customers": "customers.csv",
    "accounts": "accounts.csv",
    "transactions": "transactions.csv",
    "cards": "cards.csv",
    "loans": "loans.csv",
    "merchants": "merchants.csv",
    "subscriptions": "subscriptions.csv",
}

PRIMARY_KEYS = {
    "customers": "customer_id",
    "accounts": "account_id",
    "transactions": "transaction_id",
    "cards": "card_id",
    "loans": "loan_id",
    "merchants": "merchant_id",
    "subscriptions": "subscription_id",
}


def load_datasets():
    """Load all banking CSV datasets."""

    datasets = {}

    for name, filename in DATASETS.items():
        file_path = DATA_FOLDER / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        datasets[name] = pd.read_csv(
            file_path,
            dtype="string"
        )

    return datasets


def check_primary_key(df, column, dataset):
    """Check missing and duplicate primary key values."""

    issues = []

    if column not in df.columns:
        return [f"{dataset}: Missing column {column}"]

    missing = df[column].isna() | df[column].str.strip().eq("")

    if missing.any():
        issues.append(
            f"{dataset}: {missing.sum()} missing {column} values"
        )

    duplicates = df[column].duplicated(keep=False)

    if duplicates.any():
        duplicate_count = df.loc[
            duplicates, column
        ].nunique()

        issues.append(
            f"{dataset}: {duplicate_count} duplicated {column} values"
        )

    return issues


def check_foreign_key(
    child_df,
    child_column,
    parent_df,
    parent_column,
    relationship
):
    """Check foreign key references against parent records."""

    issues = []

    if child_column not in child_df.columns:
        return [f"{relationship}: Missing child column {child_column}"]

    if parent_column not in parent_df.columns:
        return [f"{relationship}: Missing parent column {parent_column}"]

    child_values = child_df[child_column].str.strip()
    parent_values = parent_df[parent_column].str.strip()

    missing = child_values.isna() | child_values.eq("")

    if missing.any():
        issues.append(
            f"{relationship}: {missing.sum()} missing foreign key values"
        )

    valid_parent_values = set(parent_values.dropna())

    orphan_mask = (
        ~missing
        & ~child_values.isin(valid_parent_values)
    )

    if orphan_mask.any():
        issues.append(
            f"{relationship}: {orphan_mask.sum()} orphan records"
        )

    return issues



def check_relationship_consistency(
    child_df,
    parent_df,
    child_key,
    parent_key,
    child_customer,
    parent_customer,
    relationship
):
    """Check whether related records belong to the same customer."""

    child = child_df[
        [child_key, child_customer]
    ].rename(columns={
        child_key: "join_key",
        child_customer: "child_customer_id"
    })

    parent = parent_df[
        [parent_key, parent_customer]
    ].rename(columns={
        parent_key: "join_key",
        parent_customer: "parent_customer_id"
    })

    merged = child.merge(
        parent,
        on="join_key",
        how="inner"
    )

    mismatches = (
        merged["child_customer_id"].notna()
        & merged["parent_customer_id"].notna()
        & (
            merged["child_customer_id"]
            != merged["parent_customer_id"]
        )
    )

    count = mismatches.sum()

    if count:
        return [
            f"{relationship}: {count} customer relationship mismatches"
        ]

    return []


def run_validation():

    datasets = load_datasets()

    all_issues = []

    print("\nBANKING DATA QUALITY VALIDATION")
    print("=" * 55)

    # Primary key checks
    for dataset, column in PRIMARY_KEYS.items():

        issues = check_primary_key(
            datasets[dataset],
            column,
            dataset
        )

        all_issues.extend(issues)

    # Foreign key checks
    relationships = [
        ("accounts", "customer_id", "customers", "customer_id"),
        ("transactions", "account_id", "accounts", "account_id"),
        ("transactions", "customer_id", "customers", "customer_id"),
        ("cards", "account_id", "accounts", "account_id"),
        ("cards", "customer_id", "customers", "customer_id"),
        ("loans", "customer_id", "customers", "customer_id"),
        ("loans", "account_id", "accounts", "account_id"),
        ("subscriptions", "customer_id", "customers", "customer_id"),
        ("subscriptions", "account_id", "accounts", "account_id"),
    ]

    for child, child_key, parent, parent_key in relationships:

        issues = check_foreign_key(
            datasets[child],
            child_key,
            datasets[parent],
            parent_key,
            f"{child}.{child_key} -> {parent}.{parent_key}"
        )

        all_issues.extend(issues)

    # Customer/account ownership consistency
    ownership_checks = [
        ("transactions", "account_id", "accounts"),
        ("cards", "account_id", "accounts"),
        ("loans", "account_id", "accounts"),
        ("subscriptions", "account_id", "accounts"),
    ]

    for child, child_key, parent in ownership_checks:

        issues = check_relationship_consistency(
            datasets[child],
            datasets[parent],
            child_key,
            "account_id",
            "customer_id",
            "customer_id",
            f"{child} -> {parent}"
        )

        all_issues.extend(issues)

    # Final report
    print("\nVALIDATION RESULTS")
    print("=" * 55)

    if all_issues:
        for issue in all_issues:
            print("[FAIL]", issue)

        print(f"\nTotal failed checks: {len(all_issues)}")

    else:
        print("[PASS] All validation checks passed!")

    print(f"Datasets inspected: {len(datasets)}")
    print("=" * 55)

    return all_issues


if __name__ == "__main__":

    issues = run_validation()

    if issues:
        raise SystemExit(1)
