
def generate_business_insights(results):
    """Generate readable business insights from analysis results."""

    insights = []

    revenue = results["total_revenue"]
    profit = results["total_profit"]
    margin = results["profit_margin"]

    branch_sales = results["branch_sales"]
    product_sales = results["product_sales"]

    # Overall profitability
    if profit > 0:
        insights.append(
            f"The business generated a profit of PKR {profit:,.2f}."
        )
    elif profit < 0:
        insights.append(
            f"The business recorded a loss of PKR {abs(profit):,.2f}."
        )
    else:
        insights.append("The business reached its break-even point.")

    # Profit margin
    insights.append(
        f"The overall profit margin is {margin:.2f}%."
    )

    # Top performing branch
    if not branch_sales.empty:
        top_branch = branch_sales.idxmax()
        top_revenue = branch_sales.max()

        insights.append(
            f"{top_branch} is the top revenue-generating branch "
            f"with PKR {top_revenue:,.2f}."
        )

    # Best-selling product
    if not product_sales.empty:
        top_product = product_sales.idxmax()
        top_quantity = product_sales.max()

        insights.append(
            f"{top_product} is the best-selling product "
            f"with {top_quantity} units sold."
        )

    return insights
