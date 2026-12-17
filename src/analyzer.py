import pandas as pd


def analyze_sales_data(df):
    """
    Analyze cleaned sales data and calculate
    important business performance metrics.
    """

    print("\nStarting sales analysis...")

    df = df.copy()

    # Calculate revenue, cost, and profit
    df["Revenue"] = df["Quantity"] * df["Unit Price"]
    df["Total Cost"] = df["Quantity"] * df["Cost Price"]
    df["Profit"] = df["Revenue"] - df["Total Cost"]

    # Overall business metrics
    total_revenue = df["Revenue"].sum()
    total_cost = df["Total Cost"].sum()
    total_profit = df["Profit"].sum()

    profit_margin = (
        (total_profit / total_revenue) * 100
        if total_revenue > 0 else 0
    )

    # Product performance
    product_sales = (
        df.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
    )

    # Branch performance
    branch_sales = (
        df.groupby("Branch")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    results = {
        "total_revenue": total_revenue,
        "total_cost": total_cost,
        "total_profit": total_profit,
        "profit_margin": profit_margin,
        "product_sales": product_sales,
        "branch_sales": branch_sales,
        "detailed_data": df
    }

    print("Sales analysis completed!")

    return results