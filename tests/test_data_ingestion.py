
from src.data.fred_client import download_forex_data

def test_download_forex_data():
    df = download_forex_data()

    assert not df.empty
    assert "observation_date" in df.columns
    assert "DEXUSEU" in df.columns