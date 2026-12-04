import matplotlib.pyplot as plt 
import pandas as pd
import tensorflow as tf
from tensorflow import keras

#===================================
# 1. Carregar os dados de teste 
#===================================
print ("--- Carregando os dados de teste ---")
x_teste = pd.read_csv ("X_teste.csv")
y_teste = pd.read_csv ("Y_teste.csv")

#===========================================
# 2. CARREGAR O CÉREBRO DA IA JA SALVO
#===========================================
print("--- Carregando o modelo já salvo (.keras) ---")
modelo_preditivo = keras.models.load_model("analisador_notas_v3.keras")
print(" --- Modelo carregado com sucesso na memória do computador ---")

#======================================
# 3. AVALIAR O MODELO (A prova Final)
#======================================
print("\n --- Avaliando a IA com dados que ela nunca viu ---")
resultado_teste = modelo_preditivo.evaluate(x_teste,y_teste)
print(f"Perda (Loss) oficial no teste: {resultado_teste}")

#=======================================
# FAZER UMA PREVISÃO COM UM ALUNO NOVO
#=======================================
print("\n--- Fazendo uma previsão real ---")
# Pegando apenas o primeiro aluno da base de teste para simular um caso real
aluno_exemplo = x_teste.head(1)
nota_real = y_teste.head(1)

# A IA faz a previsão
previsao = modelo_preditivo.predict(aluno_exemplo)

print (f"Dados dos analisado: \n {aluno_exemplo}")
print(f"Nota real (Gabarito: {nota_real})")
print (f"Nota prevista pela IA: {previsao[0][0]:.2f}")

#=====================================
# 5. Gerando o gráfico de dispersão 
#=====================================
print("--- Gerando gráfico de dispersão (Previsão vs Real) ----")
# Iremos prever todas as notas da base de teste para comparar no gráfico
previsao_todas = modelo_preditivo.predict(x_teste)

plt.figure(figsize=(6,6))
plt.scatter(y_teste, previsao_todas, color="black", alpha=0.7 )
plt.title("Comparação das Notas")
plt.xlabel("Nota Real")
plt.ylabel("Nota dada pela IA")
plt.grid(True)

# Linha de referência perfeita (onde previsão = real)
plt.plot([0,1], [0,1], color="red", linestyle="--")
plt.show()