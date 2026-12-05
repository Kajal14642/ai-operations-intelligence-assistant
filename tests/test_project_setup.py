import pandas as pd

from src.app import main
from src.validator import (
    check_duplicates,
    check_missing_required_values,
    check_invalid_values
)
from src.analytics import build_business_kpis


def test_main_exists():
    assert callable(main)


def test_duplicate_detection():
    data = pd.DataFrame({
        "employee_id": ["E101", "E101", "E102"],
        "month": ["2026-04", "2026-04", "2026-04"]
    })

    duplicates = check_duplicates(data)

    assert len(duplicates) == 2


def test_missing_required_values():
    data = pd.DataFrame({
        "employee_id": ["E101", "E102"],
        "employee_name": ["Aarav Sharma", None],
        "region": ["North", "East"],
        "month": ["2026-04", "2026-04"]
    })

    missing_records = check_missing_required_values(data)

    assert len(missing_records) == 1


def test_invalid_revenue():
    data = pd.DataFrame({
        "revenue_lakh": [-5, 20],
        "target_lakh": [10, 25],
        "onboarding_count": [8, 12]
    })

    invalid_records = check_invalid_values(data)

    assert len(invalid_records) == 1


def test_business_kpis():
    data = pd.DataFrame({
        "revenue_lakh": [80],
        "target_lakh": [100],
        "onboarding_count": [20]
    })

    kpis = build_business_kpis(data)

    assert kpis["total_revenue_lakh"] == 80
    assert kpis["total_target_lakh"] == 100
    assert kpis["target_achievement_percent"] == 80
    assert kpis["total_onboarding"] == 20