
import pandas as pd


DATE_COLUMN = "observation_date"
VALUE_COLUMN = "DEXUSEU"


def validate_forex_data(df: pd.DataFrame) -> dict:
    """
    Validate the structure and quality of raw Forex data.

    Args:
        df: Raw Forex DataFrame.

    Returns:
        Dictionary containing validation results.
    """

    required_columns = [DATE_COLUMN, VALUE_COLUMN]

    # 1. Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Work on a copy to preserve the original DataFrame
    data = df.copy()

    # 2. Convert columns to appropriate data types
    data[DATE_COLUMN] = pd.to_datetime(
        data[DATE_COLUMN],
        errors="coerce"
    )

    data[VALUE_COLUMN] = pd.to_numeric(
        data[VALUE_COLUMN],
        errors="coerce"
    )

    # 3. Missing values
    missing_dates = int(data[DATE_COLUMN].isna().sum())
    missing_values = int(data[VALUE_COLUMN].isna().sum())

    # 4. Duplicate dates
    duplicate_dates = int(
        data[DATE_COLUMN].duplicated().sum()
    )

    # 5. Chronological ordering
    chronological = bool(
        data[DATE_COLUMN].dropna().is_monotonic_increasing
    )

    # 6. Positive exchange rates
    non_positive_values = int(
        (data[VALUE_COLUMN].dropna() <= 0).sum()
    )

    # 7. Date coverage
    valid_dates = data[DATE_COLUMN].dropna()

    start_date = (
        valid_dates.min().strftime("%Y-%m-%d")
        if not valid_dates.empty else None
    )

    end_date = (
        valid_dates.max().strftime("%Y-%m-%d")
        if not valid_dates.empty else None
    )

    # 8. Data types
    data_types = {
        column: str(data[column].dtype)
        for column in required_columns
    }

    results = {
        "total_observations": len(data),
        "missing_dates": missing_dates,
        "missing_exchange_rates": missing_values,
        "duplicate_dates": duplicate_dates,
        "chronological": chronological,
        "non_positive_exchange_rates": non_positive_values,
        "start_date": start_date,
        "end_date": end_date,
        "data_types": data_types,
    }

    return results
