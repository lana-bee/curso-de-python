import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Carregar a base tratada na etapa anterior
df = pd.read_csv ("escala_tensorflow.csv")

# 2. Separando as colunas X e Y
X = df.drop(columns=["nota_2","id_aluno", "nome","email"])
Y = df["nota_2"]

#print ("--- Imprimindo 1ª linhas do x ---")
#print (X.head(5))

print ("--- Imprimindo 1ª linhas do y ---")
print (X.head(5))

# 3. Dividir os dados: 80% para treino e 20% para teste 


X_train, X_test, Y_train, Y_test = train_test_split (X,Y, test_size=0.2,random_state=42)

print ("\n Dados dividos e prontos para alimentar a Rede Neural do Tensorflow")

# Gravando os 4 arquivos usados para treino e teste de Rede Neural
X_train.to_csv("X_treino.csv", index=False)
X_test.to_csv("X_teste.csv", index=False)
Y_train.to_csv("Y_treino.csv", index=False)
Y_test.to_csv("Y_teste.csv", index=False)

print ("Sucesso! Os arquivos foram gerados e salvos na pasta.")


# 5. Salvando o arquivo 100% pronto para o treinamento no Tensorflow/Keras
#df.to_csv("escala_tensorflow.csv", index=False)
#print ('\n O dataset está pronto para alimentar a Rede Neural')