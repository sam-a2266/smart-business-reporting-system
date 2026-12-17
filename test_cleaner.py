
import pandas as pd

from src.data_cleaner import clean_sales_data


messy_data = {
    "Date": [
        "2026-12-01",
        "2026-12-01",
        "2026-12-02",
        "invalid-date"
    ],
    "Product": [
        "Laptop",
        "Laptop",
        "Mouse",
        "Keyboard"
    ],
    "Quantity": [2, 2, 10, -5],
    "Unit Price": [150000, 150000, 1500, 3000],
    "Cost Price": [125000, 125000, 800, 1800],
    "Branch": ["Lahore", "Lahore", "Lahore", "Karachi"]
}

df = pd.DataFrame(messy_data)

print("Original test data:")
print(df)

cleaned_df = clean_sales_data(df)

print("\nFinal cleaned data:")
print(cleaned_df)

print("\nTest completed!")
