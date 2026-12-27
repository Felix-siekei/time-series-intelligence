from src.data.fred_client import download_forex_data
from src.data.validator import validate_forex_data
from src.data.processor import (
    process_forex_data,
    save_processed_data,
)

def run_forex_pipeline():
    """
    Execute the complete EUR/USD data engineering pipeline.

    Steps:
        1. Download raw Forex data.
        2. Validate the raw dataset.
        3. Process and clean the dataset.
        4. Save the processed dataset.
    """

    print("\n" + "=" * 50)
    print("EUR/USD DATA ENGINEERING PIPELINE")
    print("=" *50)

    #step 1: download raw data
    print("\n[1/4] Downloading raw data..")

    raw_data = download_forex_data()

    #step 2: validate raw data
    print("\n[2/4] validating raw data...")

    validation_results = validate_forex_data(raw_data)
    for check, result in validation_results.items():
        print(f"{check}: {result}")

    # Step 3: Process data
    print("\n[3/4] Processing data...")

    processed_data = process_forex_data(raw_data)

    if processed_data.empty:
        raise ValueError(
            "Processing produced an empty dataset."
        )

    # Step 4: Save processed data
    print("\n[4/4] Saving processed data...")

    output_path = save_processed_data(processed_data)

    print("\n" + "=" * 50)
    print("PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 50)

    print(f"Processed observations: {len(processed_data)}")
    print(f"First observation: {processed_data.index.min()}")
    print(f"Last observation: {processed_data.index.max()}")
    print(f"Output file: {output_path}")

    return processed_data

if __name__ == "__main__":
    run_forex_pipeline()

      