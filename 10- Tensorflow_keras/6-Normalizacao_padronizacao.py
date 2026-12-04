import pandas as pd
from sklearn.preprocessing import StandardScaler

# 1. Carregar a base tratada na etapa anterior
ct = pd.read_csv ("conversao_tipos.csv")

print ("--- Amostra antes da normalização ---")
print (ct.head())

#  2. Separar quais colunas queremos normalizar
colunas_para_normalizar = ["idade","nota_1","nota_2"]

# 3. Inicializar o pradonizador
scaler = StandardScaler()

# 4. Aplicar a normalização nas colunas escolhidas
ct[colunas_para_normalizar] = scaler.fit_transform(ct[colunas_para_normalizar])

print("--- Amostra após a Normalização (Escalonada)---")
print (ct.head())

# 5. Salvando o arquivo 100% pronto para o treinamento no Tensorflow/Keras
ct.to_csv("escala_tensorflow.csv", index=False)
print ('\n O dataset está pronto para alimentar a Rede Neural')