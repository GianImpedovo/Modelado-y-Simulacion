"""
Metodo de biseccion.

Este metodo busca una raiz de una funcion continua dentro de un intervalo
[a, b] donde f(a) y f(b) tienen signos opuestos. En cada iteracion toma el
punto medio del intervalo y conserva la mitad donde sigue habiendo cambio de
signo. Es un metodo robusto y siempre converge si se cumplen las hipotesis,
aunque suele hacerlo mas lentamente que otros metodos.
"""

import numpy as np
import matplotlib.pyplot as plt
from tabulate import tabulate


def biseccion(f, a, b, iteraciones=100, tolerancia=1e-6, precision=5):
    if f(a) * f(b) >= 0:
        raise ValueError(
            "La funcion debe tener signos opuestos en los extremos del intervalo [a, b]."
        )

    resultados = []
    for i in range(iteraciones):
        c = round((a + b) / 2.0, precision)
        fc = round(f(c), precision)
        resultados.append([i + 1, a, b, c, fc])
        print(
            tabulate(
                resultados,
                headers=["Iteracion", "a", "b", "c", "f(c)"],
                tablefmt="grid",
            )
        )

        if abs(fc) < tolerancia or (b - a) / 2.0 < tolerancia:
            return c

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    raise ValueError("El metodo no convergio o faltan iteraciones.")


def graficar_biseccion(f, a, b, raiz):
    x = np.linspace(a - 1, b + 1, 400)
    y = f(x)
    plt.plot(x, y, label="$f(x)$")
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.grid(color="gray", linestyle="--", linewidth=0.5)
    plt.scatter([raiz], [f(raiz)], color="red", label=f"Raiz aproximada: {raiz}")
    plt.legend()
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title("Metodo de Biseccion")
    plt.show()

