"""
Metodo de Monte Carlo para estimar pi.

Genera puntos aleatorios dentro de un cuadrado y cuenta cuantos caen dentro
del circulo unitario. La proporcion se usa para aproximar el valor de pi.
"""

import random


if __name__ == "__main__":
    num_puntos = 1_000_000
    puntos_dentro = 0

    for _ in range(num_puntos):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x**2 + y**2 <= 1:
            puntos_dentro += 1

    pi_estimado = (puntos_dentro / num_puntos) * 4
    print(f"Estimacion de pi usando Montecarlo: {pi_estimado}")

