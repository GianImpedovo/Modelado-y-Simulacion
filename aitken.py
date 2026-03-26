"""
Metodo de aceleracion de Aitken.

Se usa para acelerar la convergencia de una sucesion que converge lentamente.
Toma tres aproximaciones consecutivas y construye una nueva aproximacion
acelerada que, en muchos casos, se acerca mas rapido al limite.
"""


def punto_fijo_con_aitken_tabla(g, x0, tol=1e-6, max_iter=100):
    x = x0
    print(
        f"{'Iteracion':<10}{'x':<20}{'x1 = g(x)':<20}{'x2 = g(x1)':<20}"
        f"{'x_acelerado':<20}{'Error':<20}"
    )
    print("-" * 100)

    for i in range(max_iter):
        x1 = g(x)
        x2 = g(x1)

        denominador = x2 - 2 * x1 + x
        if denominador != 0:
            x_acelerado = x - (x1 - x) ** 2 / denominador
        else:
            x_acelerado = x2

        error = abs(x_acelerado - x)
        print(
            f"{i + 1:<10}{x:<20.10f}{x1:<20.10f}{x2:<20.10f}"
            f"{x_acelerado:<20.10f}{error:<20.10f}"
        )

        if error < tol:
            print(f"\nConvergencia alcanzada en la iteracion {i + 1}.")
            return x_acelerado

        x = x_acelerado

    print("\nEl metodo no converge despues del numero maximo de iteraciones.")
    return None


def g(x):
    return (2 * x - 1) ** (1 / 2)


if __name__ == "__main__":
    x0 = 2
    resultado = punto_fijo_con_aitken_tabla(g, x0)
    if resultado is not None:
        print(f"\nLa solucion aproximada es: {resultado}")

