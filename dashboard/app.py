from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="E-commerce Big Data Dashboard", layout="wide")
st.title("SMART E-COMMERCE BIG DATA DASHBOARD")
st.caption("Visualisation des KPIs issus de l'architecture Médaillon Bronze / Silver / Gold")

GOLD_DIR = Path("data/gold")
SILVER_FILE = Path("data/silver/orders_clean.csv")


def read_csv(path: Path) -> pd.DataFrame:
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()

orders = read_csv(SILVER_FILE)
daily_sales = read_csv(GOLD_DIR / "daily_sales.csv")
category_sales = read_csv(GOLD_DIR / "category_sales.csv")
top_products = read_csv(GOLD_DIR / "top_products.csv")
country_sales = read_csv(GOLD_DIR / "country_sales.csv")
payment_stats = read_csv(GOLD_DIR / "payment_stats.csv")
status_stats = read_csv(GOLD_DIR / "status_stats.csv")

if orders.empty:
    st.warning("Aucune donnée trouvée. Lancez d'abord le producer, le consumer et le pipeline ETL.")
    st.stop()

paid_orders = orders[orders["order_status"] == "paid"]
total_revenue = paid_orders["total_amount"].sum()
total_orders = len(orders)
paid_count = len(paid_orders)
avg_order_value = total_revenue / paid_count if paid_count else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Chiffre d'affaires", f"{total_revenue:,.2f} €")
col2.metric("Commandes totales", f"{total_orders:,}")
col3.metric("Commandes payées", f"{paid_count:,}")
col4.metric("Panier moyen", f"{avg_order_value:,.2f} €")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Évolution du chiffre d'affaires")
    if not daily_sales.empty:
        fig = px.line(daily_sales, x="order_date", y="revenue", markers=True)
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Ventes par catégorie")
    if not category_sales.empty:
        fig = px.bar(category_sales, x="category", y="revenue", text="revenue")
        st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Top produits")
    if not top_products.empty:
        st.dataframe(top_products.head(10), use_container_width=True)

with right:
    st.subheader("Ventes par pays")
    if not country_sales.empty:
        fig = px.pie(country_sales, names="country", values="revenue")
        st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("Méthodes de paiement")
    if not payment_stats.empty:
        fig = px.bar(payment_stats, x="payment_method", y="orders")
        st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Statuts des commandes")
    if not status_stats.empty:
        fig = px.pie(status_stats, names="order_status", values="orders")
        st.plotly_chart(fig, use_container_width=True)

st.subheader("Données Silver")
st.dataframe(orders.tail(50), use_container_width=True)
