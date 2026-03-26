"""
Regla de Simpson 3/8 compuesta.

Aplica la version 3/8 en varios subintervalos. El numero de subintervalos debe
ser multiplo de 3.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi
    n = 9
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = funcion(x)
    S = y[0] + y[-1] + 3 * np.sum(y[1:n:3]) + 3 * np.sum(y[2:n:3]) + 2 * np.sum(y[3 : n - 1 : 3])
    integral = (3 * h / 8) * S
    print(f"Integral aproximada con la regla de Simpson 3/8: {integral:.4f}")

