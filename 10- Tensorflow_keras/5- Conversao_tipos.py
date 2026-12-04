import pandas as pd

# 1. Carregar o arquivo limpo de duplicadas
li = pd.read_csv ("limpeza_inconcistencias_outliers.csv")


print ("--- Antes do Ecoding (status matriculado)")
print(li["status_matriculado"].head())

# Transfomando o texto em números binários (0 e 1)
li["status_matriculado"] = li["status_matriculado"].map({"sim":1,"não":0})

print ("--- Após do Ecoding (status matriculado)")
print(li["status_matriculado"].head())


# Salvando o resultado final
li.to_csv("conversao_tipos.csv", index=False)

print ("\n Variáveis modificadas e arquivo final salvo com sucesso!")