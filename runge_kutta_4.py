"""
Metodo de Runge-Kutta de cuarto orden.

Calcula cuatro pendientes por paso y combina esa informacion para obtener una
aproximacion mucho mas precisa que Euler y Heun, manteniendo un costo
computacional razonable.
"""

import numpy as np
from tabulate import tabulate


def f(x, y):
    return x + y


def solucion_exacta(x):
    return 2 * np.exp(x) - x - 1


def rk4_modificado(f, x0, y0, h, pasos):
    x, y = x0, y0
    solucion = [(x, y)]
    for _ in range(pasos):
        k1 = f(x, y)
        k2 = f(x + h / 2, y + (h / 2) * k1)
        k3 = f(x + h / 2, y + (h / 2) * k2)
        k4 = f(x + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x += h
        solucion.append((x, y))
    return solucion


if __name__ == "__main__":
    x0, y0, h, pasos = 0.0, 1.0, 0.1, 10
    sol_rk4_mod = rk4_modificado(f, x0, y0, h, pasos)
    sol_exacta = [
        (x, solucion_exacta(x))
        for x in np.arange(x0, x0 + (pasos + 1) * h, h)
    ]

    tabla_comparativa = []
    headers = ["x", "RK4 Modificado", "Exacta"]

    for i in range(pasos + 1):
        x = x0 + i * h
        y_rk4m = sol_rk4_mod[i][1]
        y_exacta = sol_exacta[i][1]
        tabla_comparativa.append([f"{x:.1f}", f"{y_rk4m:.6f}", f"{y_exacta:.6f}"])

    print(tabulate(tabla_comparativa, headers=headers, tablefmt="grid"))
