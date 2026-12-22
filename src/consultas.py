import sqlite3

conexao = sqlite3.connect("data/timao.db")

# Consulta 1
resultado = conexao.execute("SELECT COUNT(*) FROM partidas").fetchone()
print("Total de jogos:", resultado[0])

# Consulta 2
print("\nJogos do Corinthians como mandante:")
linhas = conexao.execute(
    "SELECT data, time_visitante, placar FROM partidas WHERE time_mandante = 'Corinthians'"
).fetchall()
for linha in linhas:
    print(linha)
    
# Consulta 3
print("\nJogos do Corinthians como visitante:")
linhas = conexao.execute(
    "SELECT data, time_mandante, placar FROM partidas WHERE time_visitante = 'Corinthians'"
).fetchall()
for linha in linhas:
    print(linha)
    
# Consulta 4
print("\nJogos por adversário:")
linhas = conexao.execute("""
    SELECT
        CASE WHEN time_mandante = 'Corinthians' THEN time_visitante
             ELSE time_mandante END AS adversario,
        COUNT(*) AS jogos
    FROM partidas
    GROUP BY adversario
""").fetchall()
for linha in linhas:
    print(linha)
    
conexao.close()