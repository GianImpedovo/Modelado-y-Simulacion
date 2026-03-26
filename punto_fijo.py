"""
Metodo del punto fijo.

La idea es reescribir una ecuacion en la forma x = g(x) e iterar:
x_(n+1) = g(x_n). Si la funcion g cumple condiciones de convergencia, la
sucesion se acerca a un punto fijo, que coincide con la solucion buscada.
"""

import math
import numpy as np
import matplotlib.pyplot as plt


def f(x):
    return math.cos(x)


def g(x):
    return math.cos(x) + x


def fixed_point_iteration(x0, tol=1e-5, max_iter=100):
    x = x0
    iter_values = [x0]
    for _ in range(max_iter):
        x_new = g(x)
        iter_values.append(x_new)
        if abs(x_new - x) < tol:
            print("Tolerance exceeded...")
            break
        x = x_new
    return x_new, iter_values


if __name__ == "__main__":
    x0 = 1.0
    root, iter_values = fixed_point_iteration(x0)

    x_vals = np.linspace(-2 * np.pi, 2 * np.pi, 400)
    y_vals = np.cos(x_vals)

    plt.plot(x_vals, y_vals, label="$f(x) = cos(x)$")
    plt.scatter(iter_values, [f(x) for x in iter_values], color="red", zorder=5)
    plt.plot(
        iter_values,
        [f(x) for x in iter_values],
        color="red",
        linestyle="--",
        zorder=5,
    )
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)
    plt.grid(color="gray", linestyle="--", linewidth=0.5)
    plt.title("Metodo del Punto Fijo para $f(x) = cos(x)$")
    plt.xlabel("$x$")
    plt.ylabel("$f(x)$")
    plt.legend()
    plt.show()

    print(f"La raiz aproximada es: {root}")

