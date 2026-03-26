"""
Regla del rectangulo medio compuesta.

Aproxima una integral dividiendo el intervalo en subintervalos y evaluando la
funcion en el punto medio de cada uno. Luego suma las areas de los rectangulos.
"""

import numpy as np


def funcion(x):
    return np.sin(x)


if __name__ == "__main__":
    a = 0
    b = np.pi
    n = 10
    h = (b - a) / n
    x_medio = np.linspace(a + h / 2, b - h / 2, n)
    integral = h * np.sum(funcion(x_medio))
    print(
        "Integral aproximada con la regla del rectangulo medio compuesta: "
        f"{integral:.4f}"
    )

