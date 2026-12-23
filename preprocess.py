import pandas as pd

# le o arquivo
df = pd.read_csv( "sales.csv")

#le as 5 primeiras linhas da tabela
#print(df.head())

#mostra quantas colunas tem na tabela, exibindo um resumo geral das tabelas( como o tipo delas)
#print(df.info())

#mostra quantas formas tem escritas em status
#print(df["status"].unique())

# converte o texto para data
df["data"]= pd.to_datetime(df["data"], format = "%Y-%m-%d", errors= "coerce")

# conferir se as datas estao certas
# print(df["data"].dtype)

# conta quantas datas nao foram convertidas
#print(df["data"].isna().sum())

#colocar os status padronizados
df["status"] = df["status"].str.strip().str.lower()

#print(df["status"].unique())

#confere se há linhas duplicadas
#print(df.duplicated().sum())

#calcula a receita
df["receita"] = df["preco_unitario"] * df["quantidade"]

#mostra o id, a qtd, o preco e a receita em ordem
#print(df[["quantidade", "preco_unitario", "receita"]].head())

df.to_csv("sale_limpo.csv", sep =";", decimal="," , index = False)


df_limpo= pd.read_csv("sale_limpo.csv", sep=";", decimal=",", parse_dates=["data"])
print(df_limpo.head())

df_limpo.info()