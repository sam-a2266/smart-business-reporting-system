
import pandas as pd
from pathlib import Path

# Create the input folder if it doesn't exist
input_folder = Path("data/input")
input_folder.mkdir(parents=True, exist_ok=True)

# Sample sales data for Lahore
lahore_data = {
    "Date": ["2026-12-01", "2026-12-02", "2026-12-03"],
    "Product": ["Laptop", "Mouse", "Keyboard"],
    "Quantity": [2, 10, 5],
    "Unit Price": [150000, 1500, 3000],
    "Cost Price": [125000, 800, 1800],
    "Branch": ["Lahore", "Lahore", "Lahore"]
}

# Sample sales data for Faisalabad
faisalabad_data = {
    "Date": ["2026-12-04", "2026-12-05", "2026-12-06"],
    "Product": ["Monitor", "Mouse", "Laptop"],
    "Quantity": [3, 15, 1],
    "Unit Price": [35000, 1500, 150000],
    "Cost Price": [28000, 800, 125000],
    "Branch": ["Faisalabad", "Faisalabad", "Faisalabad"]
}

# Sample sales data for Karachi
karachi_data = {
    "Date": ["2026-12-07", "2026-12-08", "2026-12-09"],
    "Product": ["Keyboard", "Monitor", "Mouse"],
    "Quantity": [8, 2, 20],
    "Unit Price": [3000, 35000, 1500],
    "Cost Price": [1800, 28000, 800],
    "Branch": ["Karachi", "Karachi", "Karachi"]
}

# Convert dictionaries into DataFrames
datasets = {
    "lahore.xlsx": pd.DataFrame(lahore_data),
    "faisalabad.xlsx": pd.DataFrame(faisalabad_data),
    "karachi.xlsx": pd.DataFrame(karachi_data)
}

# Save each DataFrame as an Excel file
for filename, df in datasets.items():
    file_path = input_folder / filename
    df.to_excel(file_path, index=False)
    print(f"Created: {file_path}")

print("\nAll sample Excel files created successfully!")
