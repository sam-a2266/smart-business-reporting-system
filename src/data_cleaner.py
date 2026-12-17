
import pandas as pd


def clean_sales_data(df):
    """
    Clean business sales data.

    Operations:
    1. Remove completely empty rows.
    2. Remove duplicate records.
    3. Clean column names.
    4. Convert dates and numeric columns.
    5. Handle missing values.
    6. Remove invalid sales records.
    """

    print("\nStarting data cleaning...")

    # Keep the original data unchanged
    df = df.copy()

    # 1. Remove completely empty rows
    df = df.dropna(how="all")

    # 2. Remove duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    print(f"Duplicates removed: {before - len(df)}")

    # 3. Clean column names
    df.columns = df.columns.str.strip()

    # 4. Convert Date column
    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    # 5. Convert numeric columns
    numeric_columns = [
        "Quantity",
        "Unit Price",
        "Cost Price"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # 6. Remove records with missing essential values
    required_columns = [
        "Date",
        "Product",
        "Quantity",
        "Unit Price",
        "Cost Price",
        "Branch"
    ]

    before = len(df)
    df = df.dropna(subset=required_columns)
    print(f"Rows with missing required data removed: {before - len(df)}")

    # 7. Remove invalid quantities and prices
    before = len(df)

    df = df[
        (df["Quantity"] > 0) &
        (df["Unit Price"] >= 0) &
        (df["Cost Price"] >= 0)
    ]

    print(f"Invalid sales records removed: {before - len(df)}")

    # 8. Reset row indexes
    df = df.reset_index(drop=True)

    print(f"Remaining valid records: {len(df)}")
    print("Data cleaning completed!")

    return df
