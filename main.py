
from src.excel_report import generate_excel_report
from src.insights import generate_business_insights
from src.data_loader import load_excel_files
from src.pdf_report import generate_pdf_report
from src.data_cleaner import clean_sales_data
from src.analyzer import analyze_sales_data
from src.logger import setup_logger


from config.settings import REPORTS_DIR

logger = setup_logger()


def main():
    try:
        print("\nSMART BUSINESS REPORTING SYSTEM")
        print("=" * 45)

        # 1. Load data
        sales_data = load_excel_files()

        # 2. Clean data
        cleaned_data = clean_sales_data(sales_data)

        if cleaned_data.empty:
            raise ValueError("No valid sales records available.")

        # 3. Analyze data
        results = analyze_sales_data(cleaned_data)
        # Generate automated business insights
        insights = generate_business_insights(results)

        # 4. Display business results
        print("\nBUSINESS PERFORMANCE SUMMARY")
        print("-" * 45)
        
        # Display business insights
        print("\nAUTOMATED BUSINESS INSIGHTS")
        print("-" * 45)

        for number, insight in enumerate(insights, start=1):

            print(f"{number}. {insight}")
        print(f"Total Revenue: PKR {results['total_revenue']:,.2f}")
        print(f"Total Cost: PKR {results['total_cost']:,.2f}")
        print(f"Total Profit: PKR {results['total_profit']:,.2f}")
        print(f"Profit Margin: {results['profit_margin']:.2f}%")

        print("\nPRODUCT PERFORMANCE")
        print(results["product_sales"])

        print("\nBRANCH PERFORMANCE")
        print(results["branch_sales"])

        # 5. Generate reports
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

        generate_excel_report(results)
        generate_pdf_report(results, insights)

        logger.info("All reports generated successfully.")

        print("\n" + "=" * 45)
        print("REPORT GENERATION COMPLETED!")
        print(f"Check your reports folder: {REPORTS_DIR}")

    except Exception:
        logger.exception("Application failed.")
        print("\nAn error occurred. Check the log file for details.")


if __name__ == "__main__":
    main()
