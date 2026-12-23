import pandas as pd

def concluido(df):
    return df[df["status"] =="concluido"]

def receita(df):
    return concluido(df)["receita"].sum()

def pedidos(df):
    return len(concluido(df))

def ticket_medio(df):
    return receita(df)/pedidos(df)

def clientes_unicos(df):
    return concluido(df)["cliente_id"].nunique()

def taxa_cancelamento(df):
    total = len(df)
    if(total ==0):
        return 0
    cancelados = len(df[df["status"] == "cancelado"])
    return cancelados/total

def itens_mais_comprados(df, top=10):
    return (
        concluido(df)
        .groupby("produto")["quantidade"]
        .sum()
        .reset_index()
        .sort_values(by="quantidade", ascending=False)
        .head(top)
    )