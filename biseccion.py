import numpy as np
from tabulate import tabulate


def biseccion(f, a, b, iteraciones=100, tolerancia=1e-6, precision=5):
    if f(a) * f(b) >= 0:
        raise ValueError("La funcion debe tener signos opuestos...")

    results = []
    for i in range(iteraciones):
        c = round((a + b) / 2.0, precision)
        fc = round(f(c), precision)
        results.append([i + 1, a, b, c, fc])
        print(
            tabulate(
                results,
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

    raise ValueError("El metodo no convergio...")
