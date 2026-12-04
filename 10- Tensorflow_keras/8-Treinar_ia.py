import pandas as pd
import tensorflow as tf
from tensorflow import keras

#=============================================================================
# CARREGAMENTO DOS DADOS DE TREINAMENTO DE INTELIGÊNCIA ARTIFICIAL TENSORFLOW
#=============================================================================

# 1. Carregando os dados limpos e separados nas etapas anteriores
print ("---- 1.Carregando o Dados ----")
X_train = pd.read_csv("X_treino.csv")
X_test = pd.read_csv("X_teste.csv")
Y_train = pd.read_csv("Y_treino.csv")
Y_test= pd.read_csv("Y_teste.csv")

#====================================================================
# DESENHANDO A ESTRUTURA DO NOSSO MODELO DE INTELIGÊNCIA TENSORFLOW
#====================================================================

# 1. Modelo Sequential e os Neuronios (O Desenho da Planta Baixa)
modelo = keras.Sequential(
    [
    # 1. Camada: 10 neuronios que recebem as colunas de entrada (X_train)
    keras.layers.Dense(10,activation="relu", input_shape=[X_train.shape[1]]),
    # CAMADA DE SAÍDA: 1 neuronio para prever a nota_2
    keras.layers.Dense(1)
    ]
)
# 2. As Regras de Erro e Otimização (O .compilado)
modelo.compile(
    optimizer="adam",
    loss="mse"
)

#===============================================
# 3. TREINAMENTO DE INTELIGÊNCIA (AULA PRATICA)
#===============================================
print ("--- Iniciando o Treinamento de Inteligência Artificial ---")

# O método .fit é onde a mágica acontece: entregamos as pistas e o gabarito
historico_modelo = modelo.fit (
    X_train,
    Y_train,
    epochs=100, #Quantas voltas (épocas) a IA vai ler e reestudar toda a base de dados
    verbose=-5 #Exibe a barra de progresso no terminal a cada ciclo
)

print("\n Treinamento concluido com sucesso! A IA aprendeu os padrões")

#==================================
# SALVANDO O MODELO TREINADO
#==================================
print ("\n ---Salvando o cerébro da IA---")
modelo.save("analisador_notas_v3.keras")
print ("Modelo salvo com sucesso como 'modelo_notas.keras'")