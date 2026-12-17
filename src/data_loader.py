
import pandas as pd
from pathlib import Path

from config.settings import INPUT_DIR
from src.logger import setup_logger

logger = setup_logger()


def load_excel_files(folder_path=INPUT_DIR):
    """Load and combine all Excel files from the input folder."""

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(f"Input folder not found: {folder}")

    excel_files = sorted(folder.glob("*.xlsx"))

    if not excel_files:
        raise FileNotFoundError(
            f"No Excel files found in: {folder}"
        )

    dataframes = []

    for file in excel_files:
        try:
            df = pd.read_excel(file)
            df["Source File"] = file.name
            dataframes.append(df)

            logger.info("Loaded file: %s", file.name)

        except Exception:
            logger.exception("Could not read file: %s", file.name)

    if not dataframes:
        raise ValueError("No valid Excel files could be loaded.")

    combined_data = pd.concat(dataframes, ignore_index=True)

    logger.info("Total records loaded: %s", len(combined_data))

    return combined_data
