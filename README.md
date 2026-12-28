# ¿Qué chance tenía cada selección de ganar el Mundial 2026?

*Proyecto 3 de mi serie de 10 proyectos de datos.*

Simulé el Mundial 2026 diez mil veces, usando solo partidos anteriores al 11 de junio. España, que salió campeona, ganaba el 15,1 % de las veces. Y la final que más se repitió fue Argentina - España, la misma que se jugó de verdad.

![Simulador del Mundial](img/simulador.png)

## Resultados

| Campeón | % | | Final | % |
|---|---|---|---|---|
| Argentina | 19,1 | | **Argentina - España** | **5,9** |
| **España** | **15,1** | | Argentina - Francia | 3,2 |
| Francia | 8,3 | | Brasil - España | 2,1 |
| Brasil | 6,7 | | Argentina - Brasil | 1,6 |
| Portugal | 5,8 | | Argentina - Portugal | 1,5 |

## ¿Entonces el modelo es bueno?

Acertar esta final no lo prueba. Era la más probable, pero salía 1 de cada 17 veces: hubo suerte. Es como decir que un dado va a salir 6 y que salga.

Para tener una idea mejor, miré en qué puesto del ranking llegaba cada campeón desde 1990:

| 1990 | 1994 | 1998 | 2002 | 2006 | 2010 | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 3 | 3 | 4 | 8 | 1 | 4 | 5 | 2 | 2 |

El campeón siempre estuvo entre los 8 primeros, pero el número 1 ganó una sola vez. El ranking dice bien quiénes pueden ganar, no quién va a ganar.

## El método

1. **Elo:** cada selección tiene un puntaje que sube si gana y baja si pierde, más o menos según el rival. Lo calculo con todos los partidos desde 1872.
2. **Goles:** la diferencia de Elo se convierte en goles esperados, y con Poisson sorteo el resultado.
3. **Mundial:** juego los 12 grupos, armo la llave real y sigo hasta la final.
4. **Monte Carlo:** repito todo 10.000 veces y cuento.

## Limitaciones

- Los penales se definen a cara o cruz, y no hay alargue.
- México, Estados Unidos y Canadá tienen ventaja de local en los grupos, pero no en la eliminación directa.
- El modelo no sabe de lesiones, convocados ni técnicos: solo mira resultados.
- Simplifiqué dos reglas: los desempates de grupo y qué tercero va a cada cruce.
- Los valores del Elo y de los goles esperados los elegí yo a partir de partidos anteriores.

## Cómo correrlo

```bash
python -m venv .venv
.venv\Scripts\activate          # en Mac o Linux: source .venv/bin/activate
pip install -r requirements.txt
python simulador.py             # tarda alrededor de un minuto
python campeones.py
```

## Datos

[martj42/international_results](https://github.com/martj42/international_results), licencia CC0. La llave del Mundial está en `llave.py`.
