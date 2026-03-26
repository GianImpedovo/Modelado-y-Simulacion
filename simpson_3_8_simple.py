"""
Regla de Simpson 3/8 simple.

Aproxima la integral usando un polinomio cubico sobre cuatro puntos
equiespaciados del intervalo.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi
    h = (b - a) / 3
    x1 = a + h
    x2 = a + 2 * h
    fa = funcion(a)
    fx1 = funcion(x1)
    fx2 = funcion(x2)
    fb = funcion(b)
    integral = (3 * h / 8) * (fa + 3 * fx1 + 3 * fx2 + fb)
    print(f"Integral aproximada con Simpson 3/8 simple: {integral:.4f}")

