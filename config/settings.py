
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
INPUT_DIR = DATA_DIR / "input"
OUTPUT_DIR = DATA_DIR / "output"

REPORTS_DIR = BASE_DIR / "reports"
LOG_DIR = BASE_DIR / "log"

# Report filenames
EXCEL_REPORT_NAME = "business_report.xlsx"
PDF_REPORT_NAME = "business_report.pdf"

# Business settings
CURRENCY = "PKR"
CURRENCY_SYMBOL = "PKR"

# Logging settings
LOG_FILE = LOG_DIR / "business_report.log"
LOG_LEVEL = "INFO"
