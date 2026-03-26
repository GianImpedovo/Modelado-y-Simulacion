"""
Regla del trapecio compuesta.

Extiende la regla del trapecio a varios subintervalos para mejorar la
aproximacion de la integral.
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
    integral = (h / 2) * (y[0] + 2 * np.sum(y[1:n]) + y[-1])
    print(f"Integral aproximada con la regla del trapecio compuesta: {integral:.4f}")

