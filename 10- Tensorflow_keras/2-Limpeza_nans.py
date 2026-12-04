import pandas as pd

# 1. Carregando o arquivo bruto
df = pd.read_csv ("dados_brutos.csv")

# 2. Verificar quantos valores nulos tem antes de tratar
print ("--- Valores Nulos Antes ---")
print (df.isnull().sum())

# 3. Preencher valores ausentes nas notas com a mediana da respeciva coluna
media_n2 = df["nota_2"].median()
df["nota_2"] = df["nota_2"].fillna(media_n2)

# 3. Preencher valores ausentes nas notas com a mediana da respeciva coluna
media_n1 = df["nota_1"].median()
df["nota_1"] = df["nota_1"].fillna(media_n1)

# 3. Preencher valores ausentes nas notas com a mediana da respeciva coluna
media_idade = df["idade"].median()
df["idade"] = df["idade"].fillna(media_idade)

# 4. Verificar se ainda restam nulos após o tratamento
print ("--- Valores Nulos Depois  ---")
print (df.isnull().sum())

# 5. Grava arquivos novo sem campos nans
df.to_csv("dados_sem_nan_csv",index=False)