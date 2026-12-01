"""runOne: una evolución corta (10 generaciones) del cuadrado, para observar el método. No reporta resultados."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src import grn

grn.configurar(TAM=16, GENES=6, LAMBDA=0.5, FORMADA=10, HASTA=40, PESO_REPOSO=30, POBLACION=20, GENERACIONES=10,
               ELITE=2, TAM_GENOMA=2 * 6 * 6 + 6)
grn.configurar(objetivo=grn.crear_objetivo("cuadrado"))
mejor, curva = grn.evolucionar("tiempo", 0)
print("error por generación:", [round(float(e), 4) for e in curva])
