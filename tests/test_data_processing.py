
import pandas as pd
import pytest

from src.data.processor import process_forex_data

def test_process_valid_forex_data():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-03",
            "2024-01-01",
            "2024-01-02",
        ],
        "DEXUSEU": [1.12, 1.10, 1.11],
    })

    result = process_forex_data(df)

    assert len(result) == 3
    assert isinstance(result.index, pd.DatetimeIndex)
    assert result.index.is_monotonic_increasing
    assert result.index.name == "date"
    assert "eur_usd" in result.columns

def test_remove_duplicate_dates():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-01",
            "2024-01-01",
            "2024-01-02",
        ],
        "DEXUSEU": [1.10, 1.15, 1.12],
    })

    result = process_forex_data(df)
    

    assert len(result) == 2
    assert result.loc["2024-01-01", "eur_usd"] == 1.15

def test_remove_invalid_values():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-01",
            "2024-01-02",
            "2024-01-03",
        ],
        "DEXUSEU": [1.10, None, -1.12],
    })

    result = process_forex_data(df)

    assert len(result) == 1
    assert (result["eur_usd"] > 0).all()

def test_missing_required_column():

    df = pd.DataFrame({
        "observation_date": ["2024-01-01"],
    })

    with pytest.raises(ValueError):
        process_forex_data(df)