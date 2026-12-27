from pathlib import Path

import pandas as pd


DATE_COLUMN = "observation_date"
VALUE_COLUMN = "DEXUSEU"

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

def process_forex_data(df:pd.DataFrame)->pd.DataFrame:
      
    """
    Clean and transform raw EUR/USD observations.

    Processing steps:
        1. Validate required columns.
        2. Parse dates and exchange rates.
        3. Remove invalid observations.
        4. Remove duplicate dates.
        5. Sort chronologically.
        6. Set the date as the index.

    Returns:
        pd.DataFrame: Cleaned EUR/USD time series.
    """
      
      

    required_columns = [DATE_COLUMN, VALUE_COLUMN]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Work on a copy
    data = df[required_columns].copy()

     # Convert columns to appropriate types
    data[DATE_COLUMN] = pd.to_datetime(
        data[DATE_COLUMN],
        errors="coerce"
    )

    data[VALUE_COLUMN] = pd.to_numeric(
        data[VALUE_COLUMN],
        errors="coerce"
    )

    # Remove rows with invalid dates or exchange rates
    data = data.dropna(
        subset=[DATE_COLUMN, VALUE_COLUMN]
    )

    # Remove observations with non-positive exchange rates
    data = data[data[VALUE_COLUMN] > 0]

    # Remove duplicate dates, keeping the last occurrence
    data = data.drop_duplicates(
        subset=[DATE_COLUMN],
        keep="last"
    )

    # Sort observations chronologically
    data = data.sort_values(DATE_COLUMN)

    # Set date as the time series index
    data = data.set_index(DATE_COLUMN)

    # Give the index and value column meaningful names
    data.index.name = "date"
    data = data.rename(
        columns={VALUE_COLUMN: "eur_usd"}
    )

    return data



def save_processed_data(df: pd.DataFrame) -> Path:
    """
    Save the processed dataset as a CSV file.
    """

    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        PROCESSED_DATA_DIR / "eur_usd_processed.csv"
    )

    df.to_csv(output_path)

    return output_path