import pandas as pd

# 1. Carregar o arquivo limpo de duplicadas
ld = pd.read_csv ("limpeza_duplicadas.csv")

# --- Parte A: Tratamento de Inconcistência de Texto ---
# 1. Mostrar os valores único antes da limpeza
print ("--- Antes da Limpea de Texto ---")
print (ld["status_matriculado"].unique())


# 2. Padronizar: .str .strip() - remove espaços extras mas pontas e str.lower() - padroniza tudo para minúscula
# upper() - Transforma todas a letras em maiúsculas
# lower() - Transforma todas a letras em minúsculas
# title() - Transforma apenas a primeira a letra em maiúscula

ld["status_matriculado"] = (
    ld["status_matriculado"].str.strip().str.lower()
)

# 3. Mostra os valores únicos depois da Limpeza
print("\n---Após a Limpeza de Texto---")
print(ld["status_matriculado"].unique())

# --- Parte B: Tratamentos de Outliers ---
# 1. Filtra e mantém apenas alunos com idades válidas
ld = ld[(ld["idade"] >= 16) & (ld ["idade"] <= 50)]


# 2. Corrige de forma cirúrgica notas inválidas
ld.loc[ld["nota_1"] > 10, "nota_1"] = 10
# 2. Corrige de forma cirúrgica notas inválidas
ld.loc[ld["nota_1"] < 0, "nota_1"] = 0

ld.loc[ld["nota_1"] > 10, "nota_2"] = 10
ld.loc[ld["nota_1"] < 0, "nota_2"] = 0

print ("\n--- Textos padronizados e outliers tratados com sucesso! ----")

#--- Exibindo os resultados após a limpeza

# Mostra o novo painel estatístico (sem idades fora do limite)
print ("\n--- Estatística atualizada após tratar os outliers ----")
print (ld.describe())

# Mostrar a quantidade na tabela após os cortes de idade 
print (f"Total de linhas válidas após os filtros {len(ld)}")




# 4. Salvar o resultado de linhas após a remoção
ld.to_csv("limpeza_inconcistencias_outliers.csv", index=False)
print ("\n Arquivo salvo com sucesso!")