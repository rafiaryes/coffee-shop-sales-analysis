from pathlib import Path
import subprocess
import sys
import pandas as pd
import pytest

from scripts.prepare_data import (
    EXPECTED_COLUMNS,
    filter_month_slice,
    load_sales_csv,
    validate_numeric_ranges,
    validate_schema,
)


def _sample_df(rows: list[dict]) -> pd.DataFrame:
    base = {
        "transaction_id": 1,
        "transaction_date": "1/2/23",
        "transaction_time": "08:00:00",
        "transaction_qty": 1,
        "store_id": 5,
        "store_location": "Lower Manhattan",
        "product_id": 32,
        "unit_price": 3.0,
        "product_category": "Coffee",
        "product_type": "Gourmet brewed coffee",
        "product_detail": "Ethiopia Rg",
    }
    return pd.DataFrame([{**base, **r} for r in rows])


def test_load_sales_csv_strips_bom_and_validates_schema(tmp_path: Path) -> None:
    csv_file = tmp_path / "bom.csv"
    df = _sample_df([{"transaction_id": 10}])
    csv_file.write_text(df.to_csv(index=False), encoding="utf-8-sig")

    loaded = load_sales_csv(csv_file)
    assert list(loaded.columns) == list(EXPECTED_COLUMNS)
    assert len(loaded) == 1


def test_validate_schema_raises_with_missing_column_names() -> None:
    df = _sample_df([{}]).drop(columns=["unit_price", "store_location"])
    with pytest.raises(ValueError, match="store_location.*unit_price|unit_price.*store_location"):
        validate_schema(df)


def test_filter_month_slice_parses_mdy_not_dmy() -> None:
    df = _sample_df(
        [
            {"transaction_id": 1, "transaction_date": "1/2/23"},
            {"transaction_id": 2, "transaction_date": "2/1/23"},
            {"transaction_id": 3, "transaction_date": "1/31/23"},
        ]
    )
    jan = filter_month_slice(df, year=2023, month=1)
    assert list(jan["transaction_id"]) == [1, 3]


def test_filter_month_slice_raises_on_empty_result() -> None:
    df = _sample_df([{"transaction_date": "3/15/23"}])
    with pytest.raises(ValueError, match="No rows found"):
        filter_month_slice(df, year=2023, month=1)


def test_validate_numeric_values_flags_non_positive() -> None:
    df = _sample_df(
        [
            {"transaction_id": 1, "unit_price": 0.0, "transaction_qty": 2},
            {"transaction_id": 2, "unit_price": 3.5, "transaction_qty": -1},
            {"transaction_id": 3, "unit_price": 4.0, "transaction_qty": 1},
        ]
    )
    issues = validate_numeric_ranges(df)
    assert issues == {"invalid_unit_price": 1, "invalid_transaction_qty": 1}


def test_direct_pytest_collects_without_python_m() -> None:
    pytest_exe = Path(sys.executable).with_name("pytest.exe")
    if not pytest_exe.exists():
        pytest.skip("pytest.exe not present alongside interpreter")
    proc = subprocess.run(
        [str(pytest_exe), "--collect-only", "-q", "tests/test_prepare_data.py"],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
