"""
Diferencias finitas centrales.

Este script aproxima derivadas usando valores cercanos al punto de interes.
La primera derivada se estima con una formula centrada y la segunda derivada
con otra expresion centrada basada en el paso h.
"""


def f(x):
    return x**3 - 2 * x + 1


def primera_derivada(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def segunda_derivada(f, x, h):
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h**2)


if __name__ == "__main__":
    x = 2
    h = 0.1

    primera = primera_derivada(f, x, h)
    segunda = segunda_derivada(f, x, h)

    print(f"Primera derivada en x = {x}: {primera}")
    print(f"Segunda derivada en x = {x}: {segunda}")

