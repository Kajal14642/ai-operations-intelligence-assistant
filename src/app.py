import pandas as pd
from pathlib import Path

from src.data_loader import load_csv
from src.validator import run_all_validations
from src.cleaner import separate_clean_and_exception_records
from src.analytics import build_quality_summary, build_business_kpis

from database.database import (
    create_tables,
    save_records,
    get_connection
)


def clear_previous_records():
    """Clear the previous snapshot before saving a new upload."""

    connection = get_connection()

    try:
        connection.execute("DELETE FROM clean_records")
        connection.execute("DELETE FROM exception_records")
        connection.commit()

    finally:
        connection.close()


def main():

    # Step 1: Load data
    file_path = "data/raw/sample_operations_data.csv"
    data = load_csv(file_path)

    # Step 2: Validate data
    validation_report = run_all_validations(data)

    if validation_report["missing_columns"]:
        print("Missing required columns:")
        print(validation_report["missing_columns"])
        return

    # Step 3: Separate clean and exception records
    clean, exceptions = separate_clean_and_exception_records(
        data, validation_report
    )

        # Step 4: Calculate quality summary
    summary = build_quality_summary(data, validation_report)

    # Step 4.1: Calculate business KPIs
    business_kpis = build_business_kpis(clean)

    # Step 5: Create database tables
    create_tables()

    # Step 6: Clear previous snapshot
    clear_previous_records()

    # Step 7: Save records
    save_records(clean, "clean_records")
    save_records(exceptions, "exception_records")

    # Step 8: Display results
    print("\n===== AI OPERATIONS INTELLIGENCE =====")

    print("\nDATA QUALITY SUMMARY")

    for metric, value in summary.items():
        print(f"{metric}: {value}")
    print("\nBUSINESS PERFORMANCE KPIs")

    for metric, value in business_kpis.items():
        print(f"{metric}: {value}")
    print("\nDATABASE STORAGE")
    print("Clean records saved:", len(clean))
    print("Exception records saved:", len(exceptions))


if __name__ == "__main__":
    main()
