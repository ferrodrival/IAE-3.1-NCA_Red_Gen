# Una NCA como red de regulación génica evolutiva

Cada célula lleva una pequeña red de regulación génica; un algoritmo genético busca sus pesos (bitácora, 3.1).

## Resultados

Con la aptitud que exige persistencia, el disco llega a 94 % de acierto en el paso 40 (78 % en el paso 300) y el cuadrado a 92 %, que se mantiene; en 口 y en el anillo el tejido llena el cuadro sin abrir el hueco. En el cuadrado, la mutación por tiempo baja más el error (0.053) que la aleatoria (0.081) y la de estrés (0.105).

Para verlos: `python ejecutar.py` (unos 5 minutos; ver «Cómo correrlo»). Los notebooks de `exp/` también se pueden leer aquí en GitHub con sus salidas guardadas.

![Las cuatro formas objetivo y el mejor organismo en los pasos 40 y 300.](exp/exp1_formas_y_mutaciones/figs/cuatro_formas.png)

*Las cuatro formas objetivo y el mejor organismo en los pasos 40 y 300.*

![Error del mejor genoma por generación con las tres mutaciones (cuadrado, semilla 0).](exp/exp1_formas_y_mutaciones/figs/mutaciones_cuadrado.png)

*Error del mejor genoma por generación con las tres mutaciones (cuadrado, semilla 0).*

Tablas: [`mutaciones_cuadrado.csv`](exp/exp1_formas_y_mutaciones/tables/mutaciones_cuadrado.csv).

## Estructura

- `src/`: el código del método (las funciones, sin cambios respecto al notebook original) y `DESIGN.md`.
- `exp/README.md`: el índice de experimentos. Cada `exp/expN_*/` tiene su `README.md` (objetivo, hipótesis,
  métodos, problemas, indicadores y bitácora de hallazgos), el notebook con sus salidas guardadas, `figs/` y `tables/`.
- `ejecutar.py`: corre los experimentos y muestra sus resultados (las cifras de la bitácora).
- `exp/runOne.py`: una corrida pequeña para ver el método paso a paso, aparte de los resultados.
- `test/test_humo.py`: pruebas rápidas de las funciones de `src/` (`python -m pytest test`).

## Cómo correrlo

```
pip install -r requirements.txt
python ejecutar.py
```

`ejecutar.py` corre de principio a fin el notebook de cada experimento, imprime sus cifras y vuelve a guardar las
figuras y las tablas; no necesita Jupyter. Para abrir un notebook con las gráficas en pantalla:

```
pip install notebook
jupyter notebook exp/exp1_formas_y_mutaciones/exp1_formas_y_mutaciones.ipynb
```

## Licencia

El código se publica con licencia MIT (ver `LICENSE`).
