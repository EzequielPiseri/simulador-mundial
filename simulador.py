import math

import numpy as np
import pandas as pd

from llave import CRUCES, DIECISEISAVOS, GRUPOS, ubicar_terceros


def esperado(elo_a, elo_b):
    """Qué resultado se espera para A contra B, entre 0 y 1."""
    return 1 / (1 + 10 ** ((elo_b - elo_a) / 400))


K = 30             # cuánto puede cambiar el puntaje en un partido
BONUS_LOCAL = 80   # ventaja de jugar en casa, en puntos de Elo

partidos = pd.read_csv("results.csv")
antes = partidos[partidos["date"] < "2026-06-11"]
print(len(antes))

elo = {}

for p in antes.itertuples():
    elo_local = elo.get(p.home_team, 1500)
    elo_visitante = elo.get(p.away_team, 1500)

    if p.home_score > p.away_score:
        resultado = 1
    elif p.home_score == p.away_score:
        resultado = 0.5
    else:
        resultado = 0

    bonus = 0 if p.neutral else BONUS_LOCAL
    cambio = K * (resultado - esperado(elo_local + bonus, elo_visitante))

    elo[p.home_team] = elo_local + cambio
    elo[p.away_team] = elo_visitante - cambio

ranking = sorted(elo.items(), key=lambda x: x[1], reverse=True)
for puesto, (equipo, puntos) in enumerate(ranking[:10], start=1):
    print(puesto, equipo, round(puntos))


GOLES_BASE = 1.16   # goles de cada equipo cuando están parejos
PESO_ELO = 0.93     # cuánto influye la diferencia de Elo

azar = np.random.default_rng(42)


def goles_esperados(elo_a, elo_b):
    """Cuántos goles se esperan de A contra B."""
    return GOLES_BASE * math.exp(PESO_ELO * (elo_a - elo_b) / 400)


def simular_partido(elo_a, elo_b):
    """Juega un partido y devuelve los goles de cada uno."""
    goles_a = azar.poisson(goles_esperados(elo_a, elo_b))
    goles_b = azar.poisson(goles_esperados(elo_b, elo_a))
    return goles_a, goles_b


mundial = partidos[(partidos["tournament"] == "FIFA World Cup") & (partidos["date"] >= "2026-06-11")]
fase_grupos = mundial.head(72)


def jugar_grupo(equipos):
    """Simula los 6 partidos de un grupo y devuelve la tabla ordenada."""
    tabla = {e: {"puntos": 0, "dif": 0, "goles": 0} for e in equipos}

    for p in fase_grupos[fase_grupos["home_team"].isin(equipos)].itertuples():
        a, b = p.home_team, p.away_team
        bonus = 0 if p.neutral else BONUS_LOCAL
        goles_a, goles_b = simular_partido(elo[a] + bonus, elo[b])

        if goles_a > goles_b:
            tabla[a]["puntos"] += 3
        elif goles_a == goles_b:
            tabla[a]["puntos"] += 1
            tabla[b]["puntos"] += 1
        else:
            tabla[b]["puntos"] += 3

        tabla[a]["dif"] += goles_a - goles_b
        tabla[b]["dif"] += goles_b - goles_a
        tabla[a]["goles"] += goles_a
        tabla[b]["goles"] += goles_b

    return sorted(tabla.items(), key=lambda x: (x[1]["puntos"], x[1]["dif"], x[1]["goles"]), reverse=True)


def eliminatoria(a, b):
    """Juega un partido que no puede terminar empatado y devuelve al ganador."""
    goles_a, goles_b = simular_partido(elo[a], elo[b])
    if goles_a > goles_b:
        return a
    if goles_b > goles_a:
        return b
    return a if azar.random() < 0.5 else b   # penales: mitad y mitad


def jugar_mundial():
    """Simula el Mundial entero y devuelve a los dos finalistas y al campeón."""
    clasificados = {}
    terceros = []

    for letra, equipos in GRUPOS.items():
        tabla = jugar_grupo(equipos)
        clasificados["1" + letra] = tabla[0][0]
        clasificados["2" + letra] = tabla[1][0]
        equipo, datos = tabla[2]
        terceros.append((datos["puntos"], datos["dif"], datos["goles"], letra, equipo))

    mejores = {letra: equipo for *_, letra, equipo in sorted(terceros, reverse=True)[:8]}
    lugar = ubicar_terceros(list(mejores))

    gano = {}
    for n, (x, y) in DIECISEISAVOS.items():
        rival = mejores[lugar[n]] if y == "3" else clasificados[y]
        gano[n] = eliminatoria(clasificados[x], rival)
    for n, (x, y) in CRUCES.items():
        gano[n] = eliminatoria(gano[x], gano[y])

    return gano[101], gano[102], gano[104]


VECES = 10_000
campeones = {}
finales = {}

for _ in range(VECES):
    finalista_1, finalista_2, campeon = jugar_mundial()
    campeones[campeon] = campeones.get(campeon, 0) + 1
    final = tuple(sorted([finalista_1, finalista_2]))
    finales[final] = finales.get(final, 0) + 1

print("\nCampeón (%)")
for equipo, veces in sorted(campeones.items(), key=lambda x: x[1], reverse=True)[:10]:
    print(equipo, round(100 * veces / VECES, 1))

print("\nFinal más repetida (%)")
for final, veces in sorted(finales.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(final, round(100 * veces / VECES, 1))
