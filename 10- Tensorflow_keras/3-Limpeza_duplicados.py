import pandas as pd

# 1. Carregar o arquivo sem NaNs
dn = pd.read_csv("dados_sem_nan_csv")

# 2. Verificar o número de linhas antes de remover as duplicadas
print (f"Total de Linhas Antes da Limpeza de Duplicadas: {len(dn)}") #len serve para contar 

# 3. Filtrar e exibir apenas linhas duplicadas
linhas_dupli = dn[dn.duplicated(keep=False)] # o duplicated vai encontrar as linhas duplicadas e o keep=False vai exibir

print ("--- Linhas Duplicadas ---")
print (linhas_dupli)

# 4. Remover linhas que são cópias fiés uma das outras
dn.drop_duplicates(inplace=True) # O drop_duplique mantém a primeira linha que aparece e exclui as outras e o inplace autoriza a alteração dos dados dentro da memória

 # t. Verificar o número de linhas após a remoção
print (f"Total de Linhas Depois da Limpeza de Duplicadas: {len(dn)}") #len serve para contar 

# 6. Salvar o resultado de linhas após a remoção
dn.to_csv("limpeza_duplicadas.csv", index=False)