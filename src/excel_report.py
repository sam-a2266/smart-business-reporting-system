
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.utils import get_column_letter


# ==========================================
# PROFESSIONAL BLUE THEME
# ==========================================

NAVY = "12345A"
ROYAL_BLUE = "2563EB"
BRIGHT_BLUE = "3B82F6"
SKY_BLUE = "60A5FA"
SOFT_BLUE = "93C5FD"
PALE_BLUE = "DBEAFE"
LIGHT_BACKGROUND = "F1F7FE"
WHITE = "FFFFFF"
TEXT_COLOR = "263445"

BLUE_PALETTE = [
    NAVY,
    ROYAL_BLUE,
    BRIGHT_BLUE,
    SKY_BLUE,
    SOFT_BLUE,
]


# ==========================================
# GENERAL STYLING
# ==========================================

def style_header(ws, row=1):

    for cell in ws[row]:
        cell.fill = PatternFill(
            "solid",
            fgColor=NAVY
        )

        cell.font = Font(
            bold=True,
            color=WHITE,
            size=11
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    ws.row_dimensions[row].height = 25


def style_data_sheet(ws):

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for column in ws.columns:

        max_length = max(
            len(str(cell.value or ""))
            for cell in column
        )

        column_letter = get_column_letter(
            column[0].column
        )

        ws.column_dimensions[column_letter].width = min(
            max_length + 4,
            35
        )

    for row in ws.iter_rows(min_row=2):

        for cell in row:

            cell.font = Font(
                color=TEXT_COLOR,
                size=10
            )

            cell.fill = PatternFill(
                "solid",
                fgColor=LIGHT_BACKGROUND
            )


# ==========================================
# BAR CHART HELPER
# ==========================================

def create_bar_chart(
    ws,
    title,
    data_column,
    anchor,
    x_title,
    y_title,
    chart_type="col",
    color=ROYAL_BLUE
):

    if ws.max_row < 2:
        return

    chart = BarChart()

    chart.type = chart_type
    chart.style = 10
    chart.title = title
    chart.height = 8
    chart.width = 15
    chart.legend = None

    chart.x_axis.title = x_title
    chart.y_axis.title = y_title

    data = Reference(
        ws,
        min_col=data_column,
        min_row=1,
        max_row=ws.max_row
    )

    categories = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=ws.max_row
    )

    chart.add_data(
        data,
        titles_from_data=True
    )

    chart.set_categories(categories)

    if chart.series:

        chart.series[0].graphicalProperties.solidFill = color

        chart.series[0].graphicalProperties.line.solidFill = WHITE

    ws.add_chart(chart, anchor)


# ==========================================
# PIE CHART
# ==========================================

def create_branch_pie_chart(ws, anchor):

    if ws.max_row < 2:
        return

    chart = PieChart()

    chart.title = "Branch Revenue Share"

    chart.height = 8
    chart.width = 13
    chart.style = 10

    data = Reference(
        ws,
        min_col=15,
        min_row=1,
        max_row=ws.max_row
    )

    categories = Reference(
        ws,
        min_col=14,
        min_row=2,
        max_row=ws.max_row
    )

    chart.add_data(
        data,
        titles_from_data=True
    )

    chart.set_categories(categories)

    chart.dataLabels = DataLabelList()
    chart.dataLabels.showPercent = True
    chart.dataLabels.showLeaderLines = True

    if chart.series:

        for index, point in enumerate(
            chart.series[0].data_points
        ):

            point.graphicalProperties.solidFill = (
                BLUE_PALETTE[index % len(BLUE_PALETTE)]
            )

            point.graphicalProperties.line.solidFill = WHITE

    ws.add_chart(chart, anchor)


# ==========================================
# MAIN EXCEL REPORT FUNCTION
# ==========================================

def generate_excel_report(results):

    output_folder = Path("data/output")

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    report_file = output_folder / "business_report.xlsx"

    wb = Workbook()

    # ======================================
    # DASHBOARD
    # ======================================

    dashboard = wb.active
    dashboard.title = "Dashboard"

    dashboard.sheet_view.showGridLines = False

    dashboard.merge_cells("A1:L2")

    dashboard["A1"] = "BUSINESS SALES PERFORMANCE DASHBOARD"

    dashboard["A1"].font = Font(
        size=20,
        bold=True,
        color=WHITE
    )

    dashboard["A1"].fill = PatternFill(
        "solid",
        fgColor=NAVY
    )

    dashboard["A1"].alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    dashboard.row_dimensions[1].height = 30
    dashboard.row_dimensions[2].height = 25

    # ======================================
    # KPI CARDS
    # ======================================

    kpis = [
        (
            "A4:C4",
            "A5:C6",
            "TOTAL REVENUE",
            f"PKR {results['total_revenue']:,.0f}",
            ROYAL_BLUE
        ),
        (
            "D4:F4",
            "D5:F6",
            "TOTAL COST",
            f"PKR {results['total_cost']:,.0f}",
            BRIGHT_BLUE
        ),
        (
            "G4:I4",
            "G5:I6",
            "TOTAL PROFIT",
            f"PKR {results['total_profit']:,.0f}",
            NAVY
        ),
        (
            "J4:L4",
            "J5:L6",
            "PROFIT MARGIN",
            f"{results['profit_margin']:.2f}%",
            SKY_BLUE
        ),
    ]

    for header_range, value_range, label, value, color in kpis:

        dashboard.merge_cells(header_range)
        dashboard.merge_cells(value_range)

        header_cell = dashboard[
            header_range.split(":")[0]
        ]

        value_cell = dashboard[
            value_range.split(":")[0]
        ]

        header_cell.value = label
        header_cell.fill = PatternFill(
            "solid",
            fgColor=color
        )

        header_cell.font = Font(
            bold=True,
            color=WHITE,
            size=10
        )

        header_cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

        value_cell.value = value

        value_cell.fill = PatternFill(
            "solid",
            fgColor=PALE_BLUE
        )

        value_cell.font = Font(
            bold=True,
            color=NAVY,
            size=16
        )

        value_cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    # ======================================
    # CHART DATA
    # ======================================

    dashboard["N1"] = "Branch"
    dashboard["O1"] = "Revenue"

    for row_number, (branch, revenue) in enumerate(
        results["branch_sales"].items(),
        start=2
    ):

        dashboard.cell(row_number, 14, str(branch))
        dashboard.cell(row_number, 15, float(revenue))

    dashboard["Q1"] = "Product"
    dashboard["R1"] = "Units Sold"

    for row_number, (product, quantity) in enumerate(
        results["product_sales"].items(),
        start=2
    ):

        dashboard.cell(row_number, 17, str(product))
        dashboard.cell(row_number, 18, float(quantity))

    # ======================================
    # FINANCIAL CHART DATA
    # ======================================

    dashboard["T1"] = "Metric"
    dashboard["U1"] = "Amount"

    financial_items = [
        ("Revenue", results["total_revenue"]),
        ("Cost", results["total_cost"]),
        ("Profit", results["total_profit"]),
    ]

    for row_number, (metric, amount) in enumerate(
        financial_items,
        start=2
    ):

        dashboard.cell(row_number, 20, metric)
        dashboard.cell(row_number, 21, float(amount))

    # ======================================
    # CHART 1: BRANCH REVENUE
    # ======================================

    create_bar_chart(
        dashboard,
        "Revenue by Branch",
        15,
        "A9",
        "Branch",
        "Revenue (PKR)",
        "col",
        ROYAL_BLUE
    )

    # ======================================
    # CHART 2: PRODUCT SALES
    # ======================================

    product_chart = BarChart()

    product_chart.type = "bar"
    product_chart.style = 10
    product_chart.title = "Units Sold by Product"

    product_chart.x_axis.title = "Units Sold"
    product_chart.y_axis.title = "Product"

    product_chart.height = 8
    product_chart.width = 15
    product_chart.legend = None

    product_data = Reference(
        dashboard,
        min_col=18,
        min_row=1,
        max_row=len(results["product_sales"]) + 1
    )

    product_categories = Reference(
        dashboard,
        min_col=17,
        min_row=2,
        max_row=len(results["product_sales"]) + 1
    )

    product_chart.add_data(
        product_data,
        titles_from_data=True
    )

    product_chart.set_categories(
        product_categories
    )

    if product_chart.series:

        product_chart.series[0].graphicalProperties.solidFill = BRIGHT_BLUE

    dashboard.add_chart(
        product_chart,
        "G9"
    )

    # ======================================
    # CHART 3: FINANCIAL OVERVIEW
    # ======================================

    financial_chart = BarChart()

    financial_chart.type = "col"
    financial_chart.style = 10
    financial_chart.title = "Financial Overview"

    financial_chart.y_axis.title = "Amount (PKR)"

    financial_chart.height = 8
    financial_chart.width = 15
    financial_chart.legend = None

    financial_data = Reference(
        dashboard,
        min_col=21,
        min_row=1,
        max_row=4
    )

    financial_categories = Reference(
        dashboard,
        min_col=20,
        min_row=2,
        max_row=4
    )

    financial_chart.add_data(
        financial_data,
        titles_from_data=True
    )

    financial_chart.set_categories(
        financial_categories
    )

    if financial_chart.series:

        financial_chart.series[0].graphicalProperties.solidFill = SKY_BLUE

    dashboard.add_chart(
        financial_chart,
        "A26"
    )

    # ======================================
    # CHART 4: BRANCH REVENUE PIE
    # ======================================

    create_branch_pie_chart(
        dashboard,
        "G26"
    )

    # ======================================
    # SUMMARY SHEET
    # ======================================

    summary = wb.create_sheet("Summary")

    summary_data = [
        ["Business Metric", "Value"],
        ["Total Revenue", results["total_revenue"]],
        ["Total Cost", results["total_cost"]],
        ["Total Profit", results["total_profit"]],
        ["Profit Margin", results["profit_margin"] / 100],
    ]

    for row in summary_data:
        summary.append(row)

    style_header(summary)

    summary.column_dimensions["A"].width = 25
    summary.column_dimensions["B"].width = 22

    for row in range(2, 5):
        summary.cell(row, 2).number_format = '"PKR "#,##0.00'

    summary["B5"].number_format = "0.00%"

    # ======================================
    # PRODUCTS SHEET
    # ======================================

    products = wb.create_sheet("Products")

    products.append([
        "Product",
        "Units Sold"
    ])

    for product, quantity in results["product_sales"].items():

        products.append([
            str(product),
            float(quantity)
        ])

    style_header(products)
    style_data_sheet(products)

    # ======================================
    # BRANCHES SHEET
    # ======================================

    branches = wb.create_sheet("Branches")

    branches.append([
        "Branch",
        "Revenue"
    ])

    for branch, revenue in results["branch_sales"].items():

        branches.append([
            str(branch),
            float(revenue)
        ])

    style_header(branches)
    style_data_sheet(branches)

    for row in range(2, branches.max_row + 1):

        branches.cell(
            row,
            2
        ).number_format = '"PKR "#,##0.00'

    # ======================================
    # DETAILED SALES SHEET
    # ======================================

    detailed = wb.create_sheet("Detailed Sales")

    detailed_data = results["detailed_data"]

    detailed.append(
        list(detailed_data.columns)
    )

    for row in detailed_data.itertuples(
        index=False,
        name=None
    ):

        detailed.append(list(row))

    style_header(detailed)
    style_data_sheet(detailed)

    # ======================================
    # DASHBOARD FORMATTING
    # ======================================

    for column in range(1, 13):

        dashboard.column_dimensions[
            get_column_letter(column)
        ].width = 14

    dashboard.freeze_panes = "A3"

    for column in ["N", "O", "Q", "R", "T", "U"]:

        dashboard.column_dimensions[column].hidden = True

    # ======================================
    # SAVE WORKBOOK
    # ======================================

    wb.save(report_file)

    print(f"\nExcel report created: {report_file}")

    return report_file
