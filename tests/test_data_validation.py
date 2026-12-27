
import pandas as pd
import pytest

from src.data.validator import validate_forex_data


def test_valid_forex_data():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-01",
            "2024-01-02",
            "2024-01-03",
        ],
        "DEXUSEU": [1.10, 1.11, 1.12],
    })

    result = validate_forex_data(df)

    assert result["total_observations"] == 3
    assert result["missing_dates"] == 0
    assert result["missing_exchange_rates"] == 0
    assert result["duplicate_dates"] == 0
    assert result["chronological"] is True
    assert result["non_positive_exchange_rates"] == 0


def test_duplicate_dates():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-01",
            "2024-01-01",
        ],
        "DEXUSEU": [1.10, 1.11],
    })

    result = validate_forex_data(df)

    assert result["duplicate_dates"] == 1


def test_missing_exchange_rate():

    df = pd.DataFrame({
        "observation_date": [
            "2024-01-01",
            "2024-01-02",
        ],
        "DEXUSEU": [1.10, None],
    })

    result = validate_forex_data(df)

    assert result["missing_exchange_rates"] == 1


def test_missing_required_column():

    df = pd.DataFrame({
        "observation_date": ["2024-01-01"],
    })

    with pytest.raises(ValueError):
        validate_forex_data(df)
