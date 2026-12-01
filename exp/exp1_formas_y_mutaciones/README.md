# exp1: qué formas mantiene el tejido y cómo influye la mutación

**Objetivo.** ¿Puede un genoma que solo codifica una red de regulación génica, igual en cada célula, evolucionar hasta que el tejido forme una figura y la mantenga?

**Hipótesis.** Con una aptitud que exige persistencia la forma se mantiene; lo redondo es más fácil que las esquinas, y las formas con hueco necesitan señales a distancia.

**Métodos.** Tejido de 16 × 16 con 6 genes por célula, g ← (1 − λ) g + λ σ(W g + U ḡ + b); algoritmo genético con población 60, 100 generaciones, torneo, cruce uniforme y élite 6; mutación aleatoria, por tiempo o por estrés.

**Problemas.** Disco, cuadrado, 口 y anillo; semilla 0.

**Indicadores.** Acierto por célula en el paso 40 y en el paso 300 (más alto es mejor); error del mejor genoma (más bajo es mejor).

## Bitácora de hallazgos

- 2026-09-29: la aptitud que mide un solo instante daba formas que se deshacían; se pasó a exigir persistencia.
- 2026-11-30: disco 94 → 78 %, cuadrado 92 %; 口 y anillo 82 y 83 % sin abrir el hueco. Error final: tiempo 0.053, aleatoria 0.081, estrés 0.105.
