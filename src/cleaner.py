
import pandas as pd


def add_exception_reasons(data):
    """
    Identify why each record has a data-quality issue.
    """

    result = data.copy()
    result["exception_reason"] = ""

    # 1. Duplicate employee and month
    duplicate_mask = result.duplicated(
        subset=["employee_id", "month"],
        keep=False
    )

    result.loc[duplicate_mask, "exception_reason"] += (
        "Duplicate employee-month record; "
    )

    # 2. Missing mandatory fields
    required_fields = [
        "employee_id",
        "employee_name",
        "region",
        "month"
    ]

    for column in required_fields:
        missing_mask = (
            result[column].isna()
            | result[column].astype(str).str.strip().eq("")
        )

        result.loc[missing_mask, "exception_reason"] += (
            f"Missing {column}; "
        )

    # 3. Negative revenue
    revenue = pd.to_numeric(
        result["revenue_lakh"], errors="coerce"
    )

    result.loc[revenue < 0, "exception_reason"] += (
        "Negative revenue; "
    )

    # 4. Negative target
    target = pd.to_numeric(
        result["target_lakh"], errors="coerce"
    )

    result.loc[target < 0, "exception_reason"] += (
        "Negative target; "
    )

    # 5. Invalid onboarding count
    onboarding = pd.to_numeric(
        result["onboarding_count"], errors="coerce"
    )

    invalid_onboarding = (
        onboarding.isna()
        | (onboarding < 0)
        | (onboarding % 1 != 0)
    )

    result.loc[invalid_onboarding, "exception_reason"] += (
        "Invalid onboarding count; "
    )

    # Remove unnecessary separators
    result["exception_reason"] = (
        result["exception_reason"].str.rstrip("; ")
    )

    return result


def separate_clean_and_exception_records(data, validation_report):
    """
    Separate clean records from problematic records.
    """

    exception_indexes = set()

    exception_indexes.update(
        validation_report["duplicate_records"].index
    )

    exception_indexes.update(
        validation_report["invalid_records"].index
    )

    exception_indexes.update(
        validation_report["missing_required_records"].index
    )

    exception_records = data.loc[
        data.index.isin(exception_indexes)
    ].copy()

    clean_records = data.loc[
        ~data.index.isin(exception_indexes)
    ].copy()

    # Add reasons to exception records
    exception_records = add_exception_reasons(
        exception_records
    )

    return clean_records, exception_records
