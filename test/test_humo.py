"""Pruebas rápidas de src/grn.py."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from src import grn


def test_desarrollo_y_acierto():
    grn.configurar(TAM=16, GENES=6, LAMBDA=0.5)
    obj = grn.crear_objetivo("disco")
    assert grn.acierto(obj, obj) == 100
    h = grn.desarrollar(np.zeros(2 * 6 * 6 + 6), 5)
    assert len(h) == 6 and h[0].shape == (16, 16)
