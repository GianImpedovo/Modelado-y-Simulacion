"""
Regla de Simpson simple.

Usa un polinomio cuadratico que interpola tres puntos del intervalo para
obtener una aproximacion mas precisa de la integral.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi
    m = (a + b) / 2
    fa = funcion(a)
    fm = funcion(m)
    fb = funcion(b)
    integral = (b - a) / 6 * (fa + 4 * fm + fb)
    print(f"Integral aproximada con Simpson simple: {integral:.4f}")

