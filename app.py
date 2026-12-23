import streamlit as st
import pandas as pd
import plotly.express as px
from metricas import concluido, receita, pedidos, ticket_medio, clientes_unicos,taxa_cancelamento, itens_mais_comprados

st.set_page_config(page_title="Painel de Vendas", layout="wide")
st.title("Painel de Vendas")
st.caption("Visão geral de vendas, clientes e receita mensal")
st.sidebar.image("FLUX.png", width=220)

df = pd.read_csv("sale_limpo.csv", sep=";", decimal=",")
df["data"] = pd.to_datetime(df["data"])

st.sidebar.header("Filtros")
data_inicio = st.sidebar.date_input("Data inicial", df["data"].min())
data_fim = st.sidebar.date_input("Data final", df["data"].max())

df_filtrado = df[(df["data"].dt.date >= data_inicio) & (df["data"].dt.date <= data_fim)]

col1, col2, col3, col4, col5 = st.columns([1.3, 0.8, 1.2, 0.8, 0.9])

col1.metric("Receita", f"R$ {receita(df_filtrado):,.0f}k", border =True)
col2.metric("Pedidos", pedidos(df_filtrado), border =True)
col3.metric("Ticket Médio", f"R$ {ticket_medio(df_filtrado):,.0f}k",border =True)
col4.metric("Clientes Únicos", clientes_unicos(df_filtrado),border =True)
col5.metric("Taxa de Cancelamento", f"{taxa_cancelamento(df_filtrado) * 100:.1f}%",border =True)

st.divider()

df_concluidos = concluido(df_filtrado).copy()
df_concluidos["mes"] = df_concluidos["data"].dt.to_period("M").astype(str)

receita_mensal = df_concluidos.groupby("mes")["receita"].sum().reset_index()

fig = px.area(receita_mensal, x="mes"
              , y="receita"
              , title="Receita Mensal"
              , markers=True
              ,template="plotly_dark"
              ,color_discrete_sequence=["#0095FF"]
              ,  labels={"mes": "Mês", "receita": "Receita (R$)"} )
st.plotly_chart(fig, use_container_width=True)

top_itens = itens_mais_comprados(df_filtrado).iloc[::-1]

fig_itens = px.bar(
    top_itens,
    x="quantidade",
    y="produto",
    orientation="h",
    title="Top 10 Itens Mais Comprados",
    template="plotly_dark",
    color_discrete_sequence=["#0095FF"],
    labels={"produto": "Produto", "quantidade": "Quantidade Vendida"},
)
st.plotly_chart(fig_itens, use_container_width=True)    