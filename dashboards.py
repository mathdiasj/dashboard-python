import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- CONFIG --------------------
st.set_page_config(page_title="Dashboard de Vendas", layout="wide")

# -------------------- TÍTULO --------------------
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>📊 Dashboard de Vendas</h1>",
    unsafe_allow_html=True
)

# -------------------- DATAFRAME --------------------
df = pd.read_csv("supermarket_sales.csv", sep=";", decimal=",")
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")
df["Month"] = df["Date"].dt.strftime("%Y-%m")

# -------------------- SIDEBAR --------------------
st.sidebar.header("Filtros")

month = st.sidebar.selectbox("Selecione o mês", df["Month"].unique())
cities = st.sidebar.multiselect("Selecione a cidade", df["City"].unique(), default=df["City"].unique())

df_filtered = df[(df["Month"] == month) & (df["City"].isin(cities))]

# -------------------- KPIs --------------------
total_sales = df_filtered["Total"].sum()
avg_ticket = df_filtered["Total"].mean()
num_sales = df_filtered.shape[0]

col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
col_kpi1.metric("💰 Faturamento Total", f"R$ {total_sales:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col_kpi2.metric("🛒 Ticket Médio", f"R$ {avg_ticket:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col_kpi3.metric("📦 Nº Vendas", f"{num_sales}")

st.markdown("---")

# -------------------- GRÁFICOS --------------------
col1, col2 = st.columns(2)
col3, col4, col5 = st.columns(3)

# Faturamento por dia
fig_date = px.line(df_filtered, x="Date", y="Total", color="City",
                   title="Faturamento por Dia")
fig_date.update_traces(mode="lines+markers")
col1.plotly_chart(fig_date, use_container_width=True)

# Produto mais vendido
fig_prod = px.bar(df_filtered.groupby("Product line")[["Total"]].sum().reset_index().sort_values("Total"),
                  x="Total", y="Product line", orientation="h", color="Product line",
                  title="Faturamento por Tipo de Produto")
col2.plotly_chart(fig_prod, use_container_width=True)

# Faturamento por filial
city_total = df_filtered.groupby("City")[["Total"]].sum().reset_index()
fig_city = px.bar(city_total, x="City", y="Total", color="City",
                  title="Faturamento por Filial")
col3.plotly_chart(fig_city, use_container_width=True)

# Tipo de pagamento (donut chart)
fig_kind = px.pie(df_filtered, values="Total", names="Payment", hole=0.4,
                  title="Faturamento por Forma de Pagamento")
col4.plotly_chart(fig_kind, use_container_width=True)

# Avaliação média
city_rating = df_filtered.groupby("City")[["Rating"]].mean().reset_index()
fig_rating = px.bar(city_rating, x="City", y="Rating", color="City",
                    title="Avaliação Média por Filial", text_auto=".2f")
col5.plotly_chart(fig_rating, use_container_width=True)

