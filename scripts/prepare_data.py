"""Validate the Coffee Shop Sales dataset and generate a Google Sheets slice."""

from __future__ import annotations

import argparse
from pathlib import Path
import urllib.request

import pandas as pd

EXPECTED_COLUMNS: tuple[str, ...] = (
    "transaction_id",
    "transaction_date",
    "transaction_time",
    "transaction_qty",
    "store_id",
    "store_location",
    "product_id",
    "unit_price",
    "product_category",
    "product_type",
    "product_detail",
)

DEFAULT_DATASET_URL: str = (
    "https://raw.githubusercontent.com/siglimumuni/Datasets/master/Coffee%20Shop%20Sales.csv"
)


def validate_schema(df: pd.DataFrame) -> None:
    """Verify all required dataset columns exist, raising ValueError if any are missing."""
    missing = sorted(set(EXPECTED_COLUMNS) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")


def load_sales_csv(path: Path) -> pd.DataFrame:
    """Load the sales CSV, stripping any UTF-8 BOM and validating required columns."""
    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = [str(col).strip() for col in df.columns]
    validate_schema(df)
    return df


def validate_numeric_ranges(df: pd.DataFrame) -> dict[str, int]:
    """Count rows with missing or non-positive unit_price or transaction_qty."""
    prices = pd.to_numeric(df["unit_price"], errors="coerce")
    qtys = pd.to_numeric(df["transaction_qty"], errors="coerce")
    return {
        "invalid_unit_price": int((prices.isna() | (prices <= 0)).sum()),
        "invalid_transaction_qty": int((qtys.isna() | (qtys <= 0)).sum()),
    }


def filter_month_slice(df: pd.DataFrame, year: int, month: int) -> pd.DataFrame:
    """Filter transactions for a given year and month using explicit M/D/YY parsing."""
    parsed_dates = pd.to_datetime(
        df["transaction_date"], format="%m/%d/%y", errors="coerce"
    )
    if parsed_dates.isna().any():
        bad_count = int(parsed_dates.isna().sum())
        raise ValueError(
            f"Found {bad_count} rows with unparseable transaction_date (expected M/D/YY)"
        )

    mask = (parsed_dates.dt.year == year) & (parsed_dates.dt.month == month)
    sliced = df.loc[mask].copy()
    if sliced.empty:
        raise ValueError(f"No rows found for {year:04d}-{month:02d}")
    return sliced


def download_dataset(url: str, dest: Path) -> Path:
    """Download the public CSV dataset to dest, creating parent directories if needed."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, dest)
    return dest


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint to validate the full dataset and export a monthly CSV slice."""
    parser = argparse.ArgumentParser(
        description="Validate Coffee Shop Sales CSV and export a monthly slice for Google Sheets."
    )
    parser.add_argument("--input", type=Path, default=Path("data/raw/coffee_shop_sales.csv"))
    parser.add_argument(
        "--output", type=Path, default=Path("data/processed/coffee_shop_sales_jan2023.csv")
    )
    parser.add_argument("--year", type=int, default=2023)
    parser.add_argument("--month", type=int, default=1)
    parser.add_argument("--download-if-missing", action="store_true")
    parser.add_argument("--url", type=str, default=DEFAULT_DATASET_URL)
    args = parser.parse_args(argv)

    if not args.input.exists():
        if not args.download_if_missing:
            raise FileNotFoundError(f"Dataset not found at {args.input}")
        print(f"Downloading dataset from {args.url} to {args.input}...")
        download_dataset(args.url, args.input)

    df = load_sales_csv(args.input)
    issues = validate_numeric_ranges(df)
    sliced = filter_month_slice(df, year=args.year, month=args.month)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    sliced.to_csv(args.output, index=False, encoding="utf-8")

    print(
        f"Loaded {len(df)} rows | invalid_unit_price={issues['invalid_unit_price']}, "
        f"invalid_transaction_qty={issues['invalid_transaction_qty']}"
    )
    print(f"Wrote {len(sliced)} rows for {args.year:04d}-{args.month:02d} to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
