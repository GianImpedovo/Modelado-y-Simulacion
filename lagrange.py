"""
Interpolacion de Lagrange.

Este metodo construye un polinomio que pasa exactamente por un conjunto dado
de puntos. Es util para aproximar funciones o reconstruir una expresion
polinomica a partir de datos discretos.
"""

import numpy as np
import matplotlib.pyplot as plt


def polinomio_lagrange(x, x_puntos, y_puntos):
    n = len(x_puntos)
    L = 0
    for i in range(n):
        li = 1
        for j in range(n):
            if i != j:
                li *= (x - x_puntos[j]) / (x_puntos[i] - x_puntos[j])
        L += y_puntos[i] * li
    return L


def reconstruccion_lagrange(x_puntos, y_puntos):
    n = len(x_puntos)
    coeficientes = np.zeros(n)
    for i in range(n):
        li = np.poly1d([1])
        for j in range(n):
            if i != j:
                li *= np.poly1d([1, -x_puntos[j]]) / (x_puntos[i] - x_puntos[j])
        coeficientes += y_puntos[i] * li.coefficients
    return coeficientes


if __name__ == "__main__":
    x_puntos = np.array([0, 1, 2, 3, 4])
    y_puntos = np.array([1, 2, 0, 2, 3])

    x = np.linspace(min(x_puntos) - 1, max(x_puntos) + 1, 400)
    y = [polinomio_lagrange(xi, x_puntos, y_puntos) for xi in x]

    plt.scatter(x_puntos, y_puntos, color="red", label="Puntos dados")
    plt.plot(x, y, label="Polinomio de Lagrange")
    plt.legend()
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Interpolacion de Lagrange")
    plt.grid(True)
    plt.show()

    coeficientes = reconstruccion_lagrange(x_puntos, y_puntos)
    polinomio = np.poly1d(coeficientes)
    print(f"El polinomio de Lagrange es:\n{polinomio}")

