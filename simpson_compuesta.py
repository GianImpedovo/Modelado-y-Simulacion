"""
Regla de Simpson compuesta.

Divide el intervalo en un numero par de subintervalos y aplica la idea de
Simpson en forma repetida para mejorar la aproximacion.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi
    n = 10
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = funcion(x)
    S = y[0] + y[-1] + 4 * np.sum(y[1:n:2]) + 2 * np.sum(y[2 : n - 1 : 2])
    integral = (h / 3) * S
    print(f"Integral aproximada con Simpson compuesta: {integral:.4f}")

