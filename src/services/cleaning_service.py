import pandas as pd


def clean_currency(value):

    if pd.isna(value):
        return 0

    value = str(value)

    value = (
        value
        .replace("$", "")
        .replace("USD", "")
        .replace(",", "")
        .strip()
    )

    try:
        return float(value)

    except:
        return 0


def clean_data(df):

    # CREATE SAFE COPY
    df = df.copy()

    # REMOVE DUPLICATES
    df = df.drop_duplicates().copy()

    # CLEAN STRING COLUMNS
    for column in df.select_dtypes(include="object").columns:

        df.loc[:, column] = (
            df[column]
            .astype(str)
            .str.strip()
        )

    # STANDARDIZE PRODUCT NAMES
    if "Product" in df.columns:

        df.loc[:, "Product"] = (
            df["Product"]
            .str.title()
        )

    # CLEAN REGION
    if "Region" in df.columns:

        df.loc[:, "Region"] = (
            df["Region"]
            .replace("None", pd.NA)
            .replace("nan", pd.NA)
            .fillna("Unknown")
        )

    # CLEAN UNIT PRICE
    if "Unit Price" in df.columns:

        df.loc[:, "Unit Price"] = (
            df["Unit Price"]
            .apply(clean_currency)
        )

    # CLEAN TOTAL AMOUNT
    if "Total Amount" in df.columns:

        df.loc[:, "Total Amount"] = (
            pd.to_numeric(
                df["Total Amount"],
                errors="coerce"
            )
            .fillna(0)
        )

# STANDARDIZE DATES
    if "Date" in df.columns:

        df["Date"] = (
            pd.to_datetime(
                df["Date"],
                errors="coerce"
            )
            .ffill()
            .dt.strftime("%Y-%m-%d")
        )

    return df