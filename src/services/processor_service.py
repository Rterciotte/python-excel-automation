import os
import pandas as pd

from services.cleaning_service import clean_data


def process_files(folder_path, logger):

    files = [
        f for f in os.listdir(folder_path)
        if f.endswith(".xlsx")
    ]

    logger.info(f"Found {len(files)} Excel files")

    dataframes = []

    for file in files:

        file_path = os.path.join(folder_path, file)

        logger.info(f"Processing file: {file}")

        df = pd.read_excel(file_path)

        # CLEAN DATA
        df = clean_data(df)

        dataframes.append(df)

    # ======================================
    # VALIDATE DATAFRAMES
    # ======================================

    if not dataframes:

        logger.warning(
            f"No Excel files found in: {folder_path}"
        )

        raise FileNotFoundError(
            f"No Excel files found in: {folder_path}"
        )

    combined = pd.concat(dataframes)

    logger.info(
        f"Combined dataframe created with "
        f"{len(combined)} rows"
    )

    return combined