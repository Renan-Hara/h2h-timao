import pandas as pd

jogos = pd.read_csv("data/cor_2.csv")

print("Tamanho (linhas, colunas):", jogos.shape)

print ("Colunas:", jogos.columns.tolist())

print(jogos.head())