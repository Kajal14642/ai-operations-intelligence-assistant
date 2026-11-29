"""Business KPI calculations.

Planned KPIs include total revenue, total target, target achievement,
and total onboarding count.
"""

def build_quality_summary(data, validation_report):
    """
    Create a summary of data quality issues.
    """

    total_records = len(data)

    duplicate_records = validation_report["duplicate_records"]
    invalid_records = validation_report["invalid_records"]
    missing_required_records = validation_report["missing_required_records"]
    missing_value_counts = validation_report["missing_value_counts"]

    # Collect row indexes that have at least one issue.
    problematic_indexes = set()

    problematic_indexes.update(duplicate_records.index)
    problematic_indexes.update(invalid_records.index)
    problematic_indexes.update(missing_required_records.index)

    total_problematic = len(problematic_indexes)
    total_valid = total_records - total_problematic

    summary = {
        "total_records": total_records,
        "valid_records": total_valid,
        "problematic_records": total_problematic,
        "duplicate_rows": len(duplicate_records),
        "invalid_rows": len(invalid_records),
        "missing_required_rows": len(missing_required_records),
        "total_missing_values": int(missing_value_counts.sum())
    }

    return summary

def build_business_kpis(clean_data):
    """
    Calculate business performance KPIs
    using validated clean records.
    """

    total_revenue = clean_data["revenue_lakh"].sum()

    total_target = clean_data["target_lakh"].sum()

    if total_target > 0:
        target_achievement = (
            total_revenue / total_target
        ) * 100
    else:
        target_achievement = 0

    total_onboarding = clean_data["onboarding_count"].sum()

    kpis = {
        "total_revenue_lakh": round(total_revenue, 2),
        "total_target_lakh": round(total_target, 2),
        "target_achievement_percent": round(target_achievement, 2),
        "total_onboarding": int(total_onboarding)
    }

    return kpis
