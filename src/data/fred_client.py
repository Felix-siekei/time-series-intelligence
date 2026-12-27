
from pathlib import Path

import pandas as pd
import requests


FRED_SERIES_ID = "DEXUSEU"

FRED_URL = (
    "https://fred.stlouisfed.org/graph/fredgraph.csv"
    f"?id={FRED_SERIES_ID}"
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"


def download_forex_data() -> pd.DataFrame:
    """
    Download historical EUR/USD observations from FRED.

    Returns:
        pd.DataFrame: The downloaded raw exchange-rate data.
    """

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    response = requests.get(FRED_URL, timeout=30)
    response.raise_for_status()

    output_path = RAW_DATA_DIR / "eur_usd_raw.csv"
    output_path.write_bytes(response.content)

    df = pd.read_csv(output_path)

    print(f"Downloaded {len(df)} observations.")
    print(f"Saved dataset to: {output_path}")

    return df
