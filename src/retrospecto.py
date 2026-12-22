import pandas as pd

def calcular_historico(jogos, adversario):
    """Calcula o retrospecto do Corinthians contra um adversário"""
    
    confrontos = jogos[
        ((jogos["time_mandante"] == "Corinthians") & (jogos["time_visitante"] == adversario))
        | ((jogos["time_mandante"] == adversario) & (jogos["time_visitante"] == "Corinthians"))
    ]

    # Resetar Contadores

    vitorias = 0
    empates = 0
    derrotas = 0
    gols_pro = 0
    gols_contra = 0

    # Código principal ==========

    for _, jogo in confrontos.iterrows():
        gols_mandante, gols_visitante = jogo["placar"].split(" x ")
        gols_mandante = int(gols_mandante)
        gols_visitante = int(gols_visitante)
        
        if jogo["time_mandante"] == "Corinthians":
            pro = gols_mandante
            contra = gols_visitante
        else:
            pro = gols_visitante
            contra = gols_mandante
        
        gols_pro = gols_pro + pro
        gols_contra = gols_contra + contra
        
        if pro > contra:
            vitorias = vitorias + 1
        elif pro == contra:
            empates = empates + 1
        else: derrotas = derrotas + 1

    total = len(confrontos)
    
    if total > 0:
        aproveitamento = (vitorias * 3 + empates) / (total * 3) * 100
    else:
        aproveitamento = 0
        
    return {
        "adversario": adversario,
        "jogos": total,
        "vitorias": vitorias,
        "empates": empates,
        "derrotas": derrotas,
        "gols_pro": gols_pro,
        "gols_contra": gols_contra,
        "aproveitamento": round(aproveitamento, 1),
    }

if __name__ == "__main__":
    jogos = pd.read_csv("data/cor_2.csv")
    
    for time in ["Grêmio", "Vasco da Gama"]:
        r = calcular_historico(jogos, time)
        print(f"Corinthians x {r['adversario']} ({r['jogos']} jogos)")
        print(f"{r['vitorias']}V {r['empates']}E {r['derrotas']}D")
        print(f"Gols: {r['gols_pro']} pró, {r['gols_contra']} contra")
        print(f"Aproveitamento: {r['aproveitamento']}%")
        print()

