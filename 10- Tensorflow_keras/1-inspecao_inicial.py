import pandas as pd #importando e apelidando a biblioteca panda para "pd"

# 1. Carregar o arquivo CSV sujo
db=pd.read_csv("dados_brutos.csv")

# 2. Ispecionar as primeiras linhas
print ("---Amostra Inicial(Head)---")
print (db.head())

# 3. Inspecionar tipos de dados e quantidades de valores nulos
print ("\n---Informações Estruturais(Info)-----")
print (db.info())

# 4. Estatisticas descritivas para ver médias e possíveis anomalias
print ("\n---Estatisticas Basicas (Descrive)---")
print (db.describe())