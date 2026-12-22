import sqlite3

conexao = sqlite3.connect("data/timao.db")

consulta = """
WITH jogos_timao AS (
    SELECT
        CASE WHEN time_mandante = 'Corinthians' THEN time_visitante
            ELSE time_mandante END AS adversario,
        CASE WHEN time_mandante = 'Corinthians' THEN gols_mandante
            ELSE gols_visitante END AS pro,
        CASE WHEN time_mandante = 'Corinthians' THEN gols_visitante
            ELSE gols_mandante END AS contra
    FROM partidas
)
SELECT
    adversario,
    COUNT(*) AS jogos,
    SUM(pro > contra) AS vitorias,
    SUM(pro = contra) AS empates,
    SUM(pro < contra) AS derrotas,
    SUM(pro) AS gols_pro,
    SUM(contra) AS gols_contra,
    ROUND((SUM(pro > contra) * 3 + SUM(pro = contra)) * 100.0 / (COUNT(*) * 3), 1) AS aproveitamento
FROM jogos_timao
GROUP BY adversario
"""

for linha in conexao.execute(consulta).fetchall():
    print(linha)
    
conexao.close()