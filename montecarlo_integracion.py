"""
Integracion Monte Carlo con intervalo de confianza.

Este metodo estima una integral usando muestras aleatorias uniformes en el
intervalo [a, b]. Ademas calcula un intervalo de confianza del 95%.
"""

import numpy as np


def monte_carlo_with_ci(f, a, b, N):
    x = np.random.uniform(a, b, N)
    f_x = f(x)
    mean_f = np.mean(f_x)
    s = np.std(f_x, ddof=1)

    z = 1.96
    se = s / np.sqrt(N)
    margin_error = z * se
    estimacion = (b - a) * mean_f
    ic = (estimacion - margin_error, estimacion + margin_error)

    return estimacion, ic


if __name__ == "__main__":
    integral, ic = monte_carlo_with_ci(lambda x: np.exp(-x**2), 0, 1, 10000)
    print(f"Estimacion: {integral:.6f}")
    print(f"IC 95%: [{ic[0]:.6f}, {ic[1]:.6f}]")

