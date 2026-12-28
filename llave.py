"""Grupos y llave del Mundial 2026."""

GRUPOS = {
    "A": ["Mexico", "South Africa", "South Korea", "Czech Republic"],
    "B": ["Canada", "Bosnia and Herzegovina", "Qatar", "Switzerland"],
    "C": ["Brazil", "Morocco", "Haiti", "Scotland"],
    "D": ["United States", "Paraguay", "Australia", "Turkey"],
    "E": ["Germany", "Curaçao", "Ivory Coast", "Ecuador"],
    "F": ["Netherlands", "Japan", "Sweden", "Tunisia"],
    "G": ["Belgium", "Egypt", "Iran", "New Zealand"],
    "H": ["Spain", "Cape Verde", "Saudi Arabia", "Uruguay"],
    "I": ["France", "Senegal", "Iraq", "Norway"],
    "J": ["Argentina", "Algeria", "Austria", "Jordan"],
    "K": ["Portugal", "DR Congo", "Uzbekistan", "Colombia"],
    "L": ["England", "Croatia", "Ghana", "Panama"],
}

# Número de partido: (equipo, equipo). "1E" es el primero del grupo E.
# "3" es un tercero, que se asigna según TERCEROS.
DIECISEISAVOS = {
    73: ("2A", "2B"), 74: ("1E", "3"), 75: ("1F", "2C"), 76: ("1C", "2F"),
    77: ("1I", "3"), 78: ("2E", "2I"), 79: ("1A", "3"), 80: ("1L", "3"),
    81: ("1D", "3"), 82: ("1G", "3"), 83: ("2K", "2L"), 84: ("1H", "2J"),
    85: ("1B", "3"), 86: ("1J", "2H"), 87: ("1K", "3"), 88: ("2D", "2G"),
}

# De qué grupos puede venir el tercero de cada partido.
TERCEROS = {
    74: "ABCDF", 77: "CDFGH", 79: "CEFHI", 80: "EHIJK",
    81: "BEFIJ", 82: "AEHIJ", 85: "EFGIJ", 87: "DEIJL",
}

# De octavos a la final: juegan los ganadores de esos dos partidos.
CRUCES = {
    89: (74, 77), 90: (73, 75), 91: (76, 78), 92: (79, 80),
    93: (83, 84), 94: (81, 82), 95: (86, 88), 96: (85, 87),
    97: (89, 90), 98: (93, 94), 99: (91, 92), 100: (95, 96),
    101: (97, 98), 102: (99, 100),
    104: (101, 102),
}


def ubicar_terceros(grupos, partidos=tuple(TERCEROS)):
    """Reparte los 8 mejores terceros en partidos que admitan su grupo."""
    if not partidos:
        return {}
    for g in grupos:
        if g in TERCEROS[partidos[0]]:
            resto = ubicar_terceros([x for x in grupos if x != g], partidos[1:])
            if resto is not None:
                return {partidos[0]: g, **resto}
    return None
