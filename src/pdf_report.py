

from pathlib import Path
from datetime import datetime
from xml.sax.saxutils import escape

import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)


# ==========================================
# PROFESSIONAL BLUE THEME
# ==========================================

NAVY = "#12345A"
ROYAL_BLUE = "#2563EB"
BRIGHT_BLUE = "#3B82F6"
SKY_BLUE = "#60A5FA"
SOFT_BLUE = "#93C5FD"
PALE_BLUE = "#DBEAFE"

LIGHT_BACKGROUND = "#F1F7FE"
BORDER_BLUE = "#BFDBFE"
TEXT_COLOR = "#263445"

BLUE_PALETTE = [
    NAVY,
    ROYAL_BLUE,
    BRIGHT_BLUE,
    SKY_BLUE,
    SOFT_BLUE,
    "#1D4ED8",
    "#38BDF8"
]


# ==========================================
# BRANCH REVENUE BAR CHART
# ==========================================

def create_branch_chart(branch_sales, output_folder):

    fig, ax = plt.subplots(figsize=(8, 4))

    chart_colors = [
        BLUE_PALETTE[i % len(BLUE_PALETTE)]
        for i in range(len(branch_sales))
    ]

    branch_sales.plot(
        kind="bar",
        color=chart_colors,
        edgecolor="white",
        linewidth=1.2,
        ax=ax
    )

    ax.set_title(
        "Revenue by Branch",
        fontsize=14,
        fontweight="bold",
        color=NAVY,
        pad=15
    )

    ax.set_ylabel("Revenue (PKR)", color=NAVY)
    ax.set_xlabel("Branch", color=NAVY)

    ax.tick_params(axis="x", rotation=0)
    ax.set_facecolor(LIGHT_BACKGROUND)

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.25
    )

    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color(BORDER_BLUE)

    fig.tight_layout()

    chart_file = output_folder / "branch_chart.png"

    fig.savefig(
        chart_file,
        dpi=200,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close(fig)

    return chart_file


# ==========================================
# BRANCH REVENUE PIE CHART
# ==========================================

def create_branch_pie_chart(branch_sales, output_folder):

    pie_data = branch_sales[branch_sales > 0]

    chart_file = output_folder / "branch_revenue_pie.png"

    fig, ax = plt.subplots(figsize=(7, 5))

    if pie_data.empty:

        ax.text(
            0.5,
            0.5,
            "No positive branch revenue available",
            ha="center",
            va="center",
            color=NAVY
        )

        ax.axis("off")

    else:

        chart_colors = [
            BLUE_PALETTE[i % len(BLUE_PALETTE)]
            for i in range(len(pie_data))
        ]

        wedges, texts, autotexts = ax.pie(
            pie_data.values,
            colors=chart_colors,
            autopct="%1.1f%%",
            startangle=90,
            counterclock=False,
            pctdistance=0.68,
            wedgeprops={
                "edgecolor": "white",
                "linewidth": 2
            },
            textprops={
                "color": "white",
                "fontsize": 10,
                "fontweight": "bold"
            }
        )

        ax.set_title(
            "Branch Revenue Share",
            fontsize=15,
            fontweight="bold",
            color=NAVY,
            pad=18
        )

        ax.legend(
            wedges,
            pie_data.index.astype(str),
            title="Branches",
            loc="center left",
            bbox_to_anchor=(1, 0.5),
            frameon=False
        )

        ax.axis("equal")

    fig.tight_layout()

    fig.savefig(
        chart_file,
        dpi=200,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close(fig)

    return chart_file


# ==========================================
# PRODUCT SALES CHART
# ==========================================

def create_product_chart(product_sales, output_folder):

    sorted_products = product_sales.sort_values()

    fig, ax = plt.subplots(figsize=(8, 4))

    chart_colors = [
        BLUE_PALETTE[i % len(BLUE_PALETTE)]
        for i in range(len(sorted_products))
    ]

    sorted_products.plot(
        kind="barh",
        color=chart_colors,
        edgecolor="white",
        linewidth=1.2,
        ax=ax
    )

    ax.set_title(
        "Units Sold by Product",
        fontsize=14,
        fontweight="bold",
        color=NAVY,
        pad=15
    )

    ax.set_xlabel("Quantity Sold", color=NAVY)
    ax.set_ylabel("Product", color=NAVY)

    ax.set_facecolor(LIGHT_BACKGROUND)

    ax.grid(
        axis="x",
        linestyle="--",
        alpha=0.25
    )

    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color(BORDER_BLUE)

    fig.tight_layout()

    chart_file = output_folder / "product_chart.png"

    fig.savefig(
        chart_file,
        dpi=200,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close(fig)

    return chart_file


# ==========================================
# MAIN PDF REPORT FUNCTION
# ==========================================

def generate_pdf_report(results, insights=None):

    output_folder = Path("reports")

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    pdf_file = output_folder / "business_report.pdf"

    branch_sales = results["branch_sales"]
    product_sales = results["product_sales"]

    # Generate charts

    branch_chart = create_branch_chart(
        branch_sales,
        output_folder
    )

    branch_pie_chart = create_branch_pie_chart(
        branch_sales,
        output_folder
    )

    product_chart = create_product_chart(
        product_sales,
        output_folder
    )

    # PDF settings

    document = SimpleDocTemplate(
        str(pdf_file),
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        leading=28,
        textColor=colors.HexColor(NAVY),
        alignment=TA_CENTER,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        leading=20,
        textColor=colors.HexColor(ROYAL_BLUE),
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = ParagraphStyle(
        "ReportBody",
        parent=styles["BodyText"],
        fontSize=10,
        leading=15,
        textColor=colors.HexColor(TEXT_COLOR)
    )

    date_style = ParagraphStyle(
        "DateStyle",
        parent=normal_style,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#64748B")
    )

    story = []

    # ======================================
    # REPORT TITLE
    # ======================================

    story.append(
        Paragraph(
            "BUSINESS SALES PERFORMANCE REPORT",
            title_style
        )
    )

    story.append(
        Paragraph(
            f"Generated on: "
            f"{datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            date_style
        )
    )

    story.append(Spacer(1, 25))

    # ======================================
    # EXECUTIVE SUMMARY
    # ======================================

    story.append(
        Paragraph(
            "1. Executive Summary",
            heading_style
        )
    )

    story.append(
        Paragraph(
            "This report provides an overview of business sales "
            "performance, financial results, product sales, and "
            "branch performance based on the supplied sales data.",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    # ======================================
    # FINANCIAL OVERVIEW
    # ======================================

    story.append(
        Paragraph(
            "2. Financial Overview",
            heading_style
        )
    )

    financial_data = [
        ["Business Metric", "Value"],
        [
            "Total Revenue",
            f"PKR {results['total_revenue']:,.2f}"
        ],
        [
            "Total Cost",
            f"PKR {results['total_cost']:,.2f}"
        ],
        [
            "Total Profit",
            f"PKR {results['total_profit']:,.2f}"
        ],
        [
            "Profit Margin",
            f"{results['profit_margin']:.2f}%"
        ]
    ]

    financial_table = Table(
        financial_data,
        colWidths=[250, 200]
    )

    financial_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0), (-1, 0),
                colors.HexColor(NAVY)
            ),
            (
                "TEXTCOLOR",
                (0, 0), (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0), (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0), (-1, -1),
                10
            ),
            (
                "GRID",
                (0, 0), (-1, -1),
                0.5,
                colors.HexColor(BORDER_BLUE)
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1), (-1, -1),
                [
                    colors.white,
                    colors.HexColor(LIGHT_BACKGROUND)
                ]
            ),
            (
                "PADDING",
                (0, 0), (-1, -1),
                9
            ),
        ])
    )

    story.append(financial_table)
    story.append(Spacer(1, 20))

    # ======================================
    # BRANCH PERFORMANCE
    # ======================================

    story.append(
        Paragraph(
            "3. Branch Performance",
            heading_style
        )
    )

    story.append(
        Image(
            str(branch_chart),
            width=6.5 * inch,
            height=3.25 * inch
        )
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            "Branch Revenue Share (%)",
            heading_style
        )
    )

    story.append(
        Image(
            str(branch_pie_chart),
            width=5.5 * inch,
            height=3.5 * inch
        )
    )

    story.append(PageBreak())

    # ======================================
    # PRODUCT PERFORMANCE
    # ======================================

    story.append(
        Paragraph(
            "4. Product Performance",
            heading_style
        )
    )

    story.append(
        Image(
            str(product_chart),
            width=6.5 * inch,
            height=3.25 * inch
        )
    )

    product_table_data = [
        ["Product", "Units Sold"]
    ]

    for product, quantity in product_sales.items():

        product_table_data.append([
            str(product),
            str(quantity)
        ])

    product_table = Table(
        product_table_data,
        colWidths=[250, 200]
    )

    product_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0), (-1, 0),
                colors.HexColor(ROYAL_BLUE)
            ),
            (
                "TEXTCOLOR",
                (0, 0), (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0), (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0), (-1, -1),
                0.5,
                colors.HexColor(BORDER_BLUE)
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1), (-1, -1),
                [
                    colors.white,
                    colors.HexColor(LIGHT_BACKGROUND)
                ]
            ),
            (
                "PADDING",
                (0, 0), (-1, -1),
                8
            ),
        ])
    )

    story.append(Spacer(1, 15))
    story.append(product_table)
    story.append(Spacer(1, 20))

    # ======================================
    # AUTOMATED BUSINESS INSIGHTS
    # ======================================

    story.append(
        Paragraph(
            "5. Automated Business Insights",
            heading_style
        )
    )

    if insights:

        insight_data = []

        for number, insight in enumerate(
            insights,
            start=1
        ):

            insight_paragraph = Paragraph(
                f"<b>{number}.</b> {escape(str(insight))}",
                normal_style
            )

            insight_data.append([
                insight_paragraph
            ])

        insight_table = Table(
            insight_data,
            colWidths=[450]
        )

        insight_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0), (-1, -1),
                    colors.HexColor(PALE_BLUE)
                ),
                (
                    "BOX",
                    (0, 0), (-1, -1),
                    0.8,
                    colors.HexColor(BORDER_BLUE)
                ),
                (
                    "LINEBELOW",
                    (0, 0), (-1, -2),
                    0.4,
                    colors.HexColor(BORDER_BLUE)
                ),
                (
                    "PADDING",
                    (0, 0), (-1, -1),
                    10
                ),
            ])
        )

        story.append(insight_table)

    else:

        story.append(
            Paragraph(
                "No automated insights available.",
                normal_style
            )
        )

    story.append(Spacer(1, 20))

    # ======================================
    # BUSINESS CONCLUSION
    # ======================================

    story.append(
        Paragraph(
            "6. Business Conclusion",
            heading_style
        )
    )

    story.append(
        Paragraph(
            f"The business generated PKR "
            f"{results['total_revenue']:,.2f} in revenue "
            f"and PKR {results['total_profit']:,.2f} in profit. "
            f"The overall profit margin was "
            f"{results['profit_margin']:.2f}%. "
            "These figures provide a starting point for "
            "reviewing sales and operational performance.",
            normal_style
        )
    )

    # ======================================
    # BUILD PDF
    # ======================================

    document.build(story)

    print(
        f"\nPDF report created: {pdf_file}"
    )

    return pdf_file
