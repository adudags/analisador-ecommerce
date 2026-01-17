import streamlit as st
import pandas as pd
import plotly.express as px

# ===== TÍTULO =====
st.title("🛒 Analisador de Dados de E-commerce")
st.markdown("Analise pedidos, vendas e produtos de forma interativa.")

# ===== CARREGAR DADOS =====
df = pd.read_csv("pedidos.csv")

# Mostrar tabela completa
st.subheader("📋 Dados de Pedidos")
st.dataframe(df)

# ===== FILTROS =====
st.subheader("🔎 Filtros")
categorias = st.multiselect("Selecione Categorias", df["Categoria"].unique(), default=df["Categoria"].unique())
regioes = st.multiselect("Selecione Regiões", df["Região"].unique(), default=df["Região"].unique())
produtos = st.multiselect("Selecione Produtos", df["Produto"].unique(), default=df["Produto"].unique())

df_filtrado = df[
    (df["Categoria"].isin(categorias)) &
    (df["Região"].isin(regioes)) &
    (df["Produto"].isin(produtos))
]

# ===== MÉTRICAS =====
st.subheader("💰 Métricas")
total_vendas = df_filtrado["Valor"].sum()
total_quantidade = df_filtrado["Quantidade"].sum()
ticket_medio = total_vendas / total_quantidade if total_quantidade else 0
st.metric("Total de Vendas (R$)", total_vendas)
st.metric("Quantidade Total de Produtos Vendidos", total_quantidade)
st.metric("Ticket Médio (R$/produto)", round(ticket_medio, 2))

# ===== GRÁFICOS =====
st.subheader("📈 Vendas por Produto")
fig_prod = px.bar(
    df_filtrado.groupby("Produto")["Valor"].sum().reset_index(),
    x="Produto", y="Valor", color="Produto", text="Valor"
)
st.plotly_chart(fig_prod, use_container_width=True)

st.subheader("📊 Vendas por Categoria")
fig_cat = px.pie(
    df_filtrado.groupby("Categoria")["Valor"].sum().reset_index(),
    names="Categoria", values="Valor", title="Distribuição de Vendas por Categoria"
)
st.plotly_chart(fig_cat, use_container_width=True)

st.subheader("📊 Vendas por Região")
fig_reg = px.pie(
    df_filtrado.groupby("Região")["Valor"].sum().reset_index(),
    names="Região", values="Valor", title="Distribuição de Vendas por Região"
)
st.plotly_chart(fig_reg, use_container_width=True)
