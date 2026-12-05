"""Pruebas: ejemplos conocidos y comparacion con fuerza bruta."""
import random

from min_waiting_time import minimumAverage
from swap_nodes import swapNodes


def swap_bruto(indexes, queries):
    hijos = {i: list(p) for i, p in enumerate(indexes, start=1)}

    def recorrer(nodo, h, k, salida):
        if nodo == -1:
            return
        if h % k == 0:
            hijos[nodo].reverse()
        recorrer(hijos[nodo][0], h + 1, k, salida)
        salida.append(nodo)
        recorrer(hijos[nodo][1], h + 1, k, salida)

    respuestas = []
    for k in queries:
        salida = []
        recorrer(1, 1, k, salida)
        respuestas.append(salida)
    return respuestas


def espera_bruta(customers):
    """Misma regla del enunciado, sin heap: O(n^2).

    El cocinero no conoce pedidos futuros: entre los que ya llegaron,
    prepara el mas corto.
    """
    pendientes = list(customers)
    tiempo = total = 0
    while pendientes:
        tiempo = max(tiempo, min(a for a, _ in pendientes))
        llegados = [p for p in pendientes if p[0] <= tiempo]
        a, d = min(llegados, key=lambda p: p[1])
        pendientes.remove((a, d))
        tiempo += d
        total += tiempo - a
    return total // len(customers)


def arbol_aleatorio(n):
    indexes = [[-1, -1] for _ in range(n)]
    libres = [(1, 0), (1, 1)]
    for nuevo in range(2, n + 1):
        padre, lado = libres.pop(random.randrange(len(libres)))
        indexes[padre - 1][lado] = nuevo
        libres += [(nuevo, 0), (nuevo, 1)]
    return indexes


def main():
    random.seed(1)

    assert swapNodes([(2, 3), (-1, -1), (-1, -1)], [1, 1]) == [[3, 1, 2], [2, 1, 3]]
    assert minimumAverage([(0, 3), (1, 9), (2, 6)]) == 9
    assert minimumAverage([(0, 3), (1, 9), (2, 5)]) == 8

    for _ in range(500):
        n = random.randint(1, 10)
        arbol = arbol_aleatorio(n)
        consultas = [random.randint(1, n) for _ in range(4)]
        assert swapNodes(arbol, consultas) == swap_bruto(arbol, consultas)

        clientes = [(random.randint(0, 20), random.randint(1, 10))
                    for _ in range(random.randint(1, 6))]
        assert minimumAverage(clientes) == espera_bruta(clientes)

    # Arbol en cadena de 1024 nodos: no debe fallar por recursion
    cadena = [(i + 1 if i < 1024 else -1, -1) for i in range(1, 1025)]
    assert len(swapNodes(cadena, [1] * 100)) == 100

    print("Todas las pruebas pasaron")


if __name__ == "__main__":
    main()
