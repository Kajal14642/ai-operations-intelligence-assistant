
"""Data validation rules for the Operations Intelligence Assistant."""

import pandas as pd


# 1. Define the columns our application expects.
REQUIRED_COLUMNS = [
    "employee_id",
    "employee_name",
    "region",
    "month",
    "revenue_lakh",
    "target_lakh",
    "onboarding_count",
]


# 2. Check whether required columns exist.
def check_required_columns(data):
    missing_columns = []

    for column in REQUIRED_COLUMNS:
        if column not in data.columns:
            missing_columns.append(column)

    return missing_columns


# 3. Count missing values in each column.
def check_missing_values(data):
    missing_values = data.isnull().sum()

    return missing_values


# 4. Find duplicate employee-month records.
def check_duplicates(data):
    duplicate_mask = data.duplicated(
        subset=["employee_id", "month"],
        keep=False
    )

    duplicate_records = data[duplicate_mask]

    return duplicate_records


# 5. Find invalid numerical values.
def check_invalid_values(data):
    revenue = pd.to_numeric(
        data["revenue_lakh"],
        errors="coerce"
    )

    target = pd.to_numeric(
        data["target_lakh"],
        errors="coerce"
    )

    onboarding = pd.to_numeric(
        data["onboarding_count"],
        errors="coerce"
    )

    invalid_mask = (
        (revenue < 0)
        | (target < 0)
        | (onboarding < 0)
        | (onboarding % 1 != 0)
        | (revenue.isna() & data["revenue_lakh"].notna())
        | (target.isna() & data["target_lakh"].notna())
        | (onboarding.isna() & data["onboarding_count"].notna())
    )

    invalid_records = data[invalid_mask]

    return invalid_records


def check_missing_required_values(data):
    """Find rows with missing mandatory information."""

    required_fields = [
        "employee_id",
        "employee_name",
        "region",
        "month"
    ]

    missing_mask = data[required_fields].isnull().any(axis=1)

    return data[missing_mask]



def run_all_validations(data):
    """
    Run all data quality checks and return one report.
    """

    # Check whether all expected columns exist.
    missing_columns = check_required_columns(data)

    # If columns are missing, other checks may fail.
    if missing_columns:
        return {
            "missing_columns": missing_columns,
            "missing_value_counts": None,
            "duplicate_records": None,
            "invalid_records": None,
            "missing_required_records": None
        }

    # Run all validation checks.
    report = {
        "missing_columns": missing_columns,
        "missing_value_counts": check_missing_values(data),
        "duplicate_records": check_duplicates(data),
        "invalid_records": check_invalid_values(data),
        "missing_required_records": check_missing_required_values(data)
    }

    return report

