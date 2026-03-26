"""
Regla del trapecio simple.

Aproxima la integral en un solo intervalo reemplazando la curva por una recta
entre los extremos del tramo.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi / 2
    fa = funcion(a)
    fb = funcion(b)
    integral = (b - a) / 2 * (fa + fb)
    print(f"Integral aproximada con la regla del trapecio simple: {integral:.4f}")

