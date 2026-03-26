"""
Metodo de Newton-Raphson.

Este metodo encuentra raices de f(x) = 0 usando la recta tangente de la
funcion en cada iteracion. Suele converger muy rapido cuando el valor inicial
esta cerca de la raiz, pero requiere la derivada y puede fallar si esta es
cero o si el punto inicial es inadecuado.
"""

import numpy as np
import matplotlib.pyplot as plt
from tabulate import tabulate


def derivative(f, x, dx=1e-6):
    return (f(x + dx) - f(x - dx)) / (2 * dx)


def newton_raphson(f, valor_inicial, iteraciones=100, tolerancia=1e-6, precision=5):
    x = valor_inicial
    resultados = []

    for i in range(iteraciones):
        fx = round(f(x), precision)
        dfx = round(derivative(f, x, dx=tolerancia), precision)
        if dfx == 0:
            raise ValueError("La derivada es cero. El metodo no puede continuar.")

        x_new = round(x - fx / dfx, precision)
        resultados.append([i + 1, x, fx, dfx, x_new])
        print(
            tabulate(
                resultados,
                headers=["Iteracion", "x", "f(x)", "f'(x)", "Resultado"],
                tablefmt="grid",
            )
        )

        if abs(x_new - x) < tolerancia:
            return x_new

        x = x_new

    raise ValueError("El metodo no convergio o faltan iteraciones.")


def graficar(f, raiz):
    x = np.linspace(0, 3, 400)
    y = f(x)
    plt.plot(x, y, label="$f(x)$")
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.grid(color="gray", linestyle="--", linewidth=0.5)
    plt.plot(raiz, f(raiz), "ro", label=f"Raiz: x = {raiz:.5f}")
    plt.legend()
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Grafica de la funcion y su raiz")
    plt.show()


def f(x):
    return x**3 - x - 4


if __name__ == "__main__":
    valor_inicial = 1.0
    raiz = newton_raphson(f, valor_inicial)
    print(f"La raiz encontrada es: {raiz}")
    graficar(f, raiz)

