"""En qué puesto del ranking Elo llegaba cada campeón, el día antes del Mundial."""
import pandas as pd

K = 30
BONUS_LOCAL = 80

CAMPEONES = {
    "1990": "Germany", "1994": "Brazil", "1998": "France", "2002": "Brazil",
    "2006": "Italy", "2010": "Spain", "2014": "Germany", "2018": "France",
    "2022": "Argentina", "2026": "Spain",
}

partidos = pd.read_csv("results.csv")
mundiales = partidos[partidos["tournament"] == "FIFA World Cup"]


def ranking_antes_de(fecha):
    """Calcula el Elo con todos los partidos anteriores a esa fecha."""
    elo = {}
    for p in partidos[partidos["date"] < fecha].itertuples():
        a = elo.get(p.home_team, 1500)
        b = elo.get(p.away_team, 1500)
        bonus = 0 if p.neutral else BONUS_LOCAL
        esperado = 1 / (1 + 10 ** ((b - a - bonus) / 400))
        resultado = 1 if p.home_score > p.away_score else 0.5 if p.home_score == p.away_score else 0
        cambio = K * (resultado - esperado)
        elo[p.home_team] = a + cambio
        elo[p.away_team] = b - cambio
    return elo


for anio, campeon in CAMPEONES.items():
    este = mundiales[mundiales["date"].str.startswith(anio)]
    elo = ranking_antes_de(este["date"].min())
    equipos = sorted(set(este["home_team"]) | set(este["away_team"]), key=lambda e: elo.get(e, 1500), reverse=True)
    print(anio, campeon, "puesto", equipos.index(campeon) + 1, "de", len(equipos))
