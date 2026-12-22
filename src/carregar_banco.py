import sqlite3
import pandas as pd

# --- Extract ---

jogos = pd.read_csv("data/cor_2.csv")

# --- Transform ---

gols = jogos["placar"].str.split(" x ", expand=True).astype(int)
jogos["gols_mandante"] = gols[0]
jogos["gols_visitante"] = gols[1]
jogos = jogos.drop(columns=["placar"])

# --- Load ---

conexao = sqlite3.connect("data/timao.db")
jogos.to_sql("partidas", conexao, if_exists="replace", index=False)
conexao.close()

print(f"{len(jogos)} jogos carregados no banco.")