import streamlit as st
import pandas as pd
import plotly.express as px
from metricas import concluido, receita, pedidos, ticket_medio, clientes_unicos,taxa_cancelamento

st.set_page_config(page_title="Painel de Vendas", layout="wide")
st.title("Painel de Vendas")

df = pd.read_csv("sale_limpo.csv", sep=";", decimal=",")
df["data"] = pd.to_datetime(df["data"])

st.sidebar.header("Filtros")
data_inicio = st.sidebar.date_input("Data inicial", df["data"].min())
data_fim = st.sidebar.date_input("Data final", df["data"].max())

df_filtrado = df[(df["data"].dt.date >= data_inicio) & (df["data"].dt.date <= data_fim)]

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Receita", f"R$ {receita(df_filtrado):,.2f}")
col2.metric("Pedidos", pedidos(df_filtrado))
col3.metric("Ticket Médio", f"R$ {ticket_medio(df_filtrado):,.2f}")
col4.metric("Clientes Únicos", clientes_unicos(df_filtrado))
col5.metric("Taxa de Cancelamento", f"{taxa_cancelamento(df_filtrado) * 100:.1f}%")

df_concluidos = concluido(df_filtrado).copy()
df_concluidos["mes"] = df_concluidos["data"].dt.to_period("M").astype(str)

receita_mensal = df_concluidos.groupby("mes")["receita"].sum().reset_index()

fig = px.line(receita_mensal, x="mes", y="receita", title="Receita Mensal", markers=True,  labels={"mes": "Mês", "receita": "Receita (R$)"} )
st.plotly_chart(fig, use_container_width=True)