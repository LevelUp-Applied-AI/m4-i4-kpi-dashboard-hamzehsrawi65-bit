import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sqlalchemy import create_engine

sns.set_palette("colorblind")

def connect_db():
    db_url = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/amman_market"
    )
    return create_engine(db_url)

def extract_data(engine):
    return {
        "customers": pd.read_sql("SELECT * FROM customers", engine),
        "products": pd.read_sql("SELECT * FROM products", engine),
        "orders": pd.read_sql("SELECT * FROM orders", engine),
        "order_items": pd.read_sql("SELECT * FROM order_items", engine),
    }

def compute_kpis(data):
    orders = data["orders"][data["orders"]["status"] != "cancelled"].copy()
    items = data["order_items"][data["order_items"]["quantity"] <= 100].copy()
    orders["order_date"] = pd.to_datetime(orders["order_date"])

    df = items.merge(orders, on="order_id")
    df = df.merge(data["products"], on="product_id")
    df = df.merge(data["customers"], on="customer_id")

    df["revenue"] = df["quantity"] * df["unit_price"]

    return {
        "df": df,
        "total_revenue": df["revenue"].sum(),
        "monthly_revenue": df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum().reset_index(),
        "weekly_orders": df.groupby(df["order_date"].dt.to_period("W"))["order_id"].nunique().reset_index(name="order_count"),
        "revenue_by_city": df.groupby("city")["revenue"].sum().reset_index(),
        "order_totals": df.groupby(["order_id", "category"])["revenue"].sum().reset_index(),
    }

def run_statistical_tests(data):
    order_totals = compute_kpis(data)["order_totals"]
    groups = [g["revenue"].values for _, g in order_totals.groupby("category") if len(g) > 1]
    stat, p = stats.f_oneway(*groups)
    return {"anova": {"statistic": stat, "p_value": p}}

def create_visualizations(kpis, stats):
    os.makedirs("output", exist_ok=True)

def main():
    engine = connect_db()
    data = extract_data(engine)
    kpis = compute_kpis(data)
    stats = run_statistical_tests(data)
    create_visualizations(kpis, stats)

    print("Total Revenue:", kpis["total_revenue"])
    print("ANOVA Result:", stats)

if __name__ == "__main__":
    main()
