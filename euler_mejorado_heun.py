"""
Metodo de Euler mejorado (Heun).

Primero hace una prediccion con Euler y luego corrige el valor usando el
promedio entre la pendiente inicial y la pendiente en el punto predicho.
Eso mejora la precision respecto del Euler clasico.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


def euler_mejorado(f, y0, t0, tf, h):
    t = np.arange(t0, tf + h, h)
    y = np.zeros_like(t)
    y[0] = y0
    for i in range(len(t) - 1):
        y_pred = y[i] + h * f(t[i], y[i])
        y[i + 1] = y[i] + h * (f(t[i], y[i]) + f(t[i] + h, y_pred)) / 2
    return t, y


def f(t, y):
    return 0.4 * t * y


def sol_exacta(y0, t):
    return (1 / np.exp(0.2)) * np.exp(0.2 * t**2)


if __name__ == "__main__":
    y0, t0, tf, h = 1, 1, 2, 0.1
    t, y_eul_mej = euler_mejorado(f, y0, t0, tf, h)
    y_real = sol_exacta(y0, t)

    tabla = pd.DataFrame({"Tiempo": t, "Exacta": y_real, "Euler Mejorado": y_eul_mej})
    print(tabla)

    plt.figure(figsize=(8, 5))
    plt.plot(t, y_real, label="Solucion Exacta", color="blue", linestyle="-", linewidth=2)
    plt.plot(
        t,
        y_eul_mej,
        label="Euler Mejorado",
        color="green",
        linestyle="dashdot",
        linewidth=2,
        marker="d",
    )
    plt.xlabel("Tiempo")
    plt.ylabel("Solucion y")
    plt.title("Comparacion de Metodos Numericos para EDO")
    plt.legend()
    plt.grid()
    plt.show()

