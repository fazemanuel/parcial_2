"""HackerRank - Swap Nodes [Algo] (Trees).

https://www.hackerrank.com/challenges/swap-nodes-algo/problem
"""
import sys


def inorder(izq, der):
    """Recorrido inorden iterativo desde la raiz (nodo 1). O(n)."""
    resultado = []
    pila = []
    nodo = 1
    while pila or nodo != -1:
        while nodo != -1:              # bajar por la izquierda
            pila.append(nodo)
            nodo = izq[nodo]
        nodo = pila.pop()
        resultado.append(nodo)         # visitar
        nodo = der[nodo]               # pasar a la derecha
    return resultado


def swapNodes(indexes, queries):
    n = len(indexes)
    izq = [-1] * (n + 1)
    der = [-1] * (n + 1)
    for i, (a, b) in enumerate(indexes, start=1):      # O(n)
        izq[i], der[i] = a, b

    # Profundidad de cada nodo (la raiz es 1). Los intercambios no la cambian.
    profundidad = [0] * (n + 1)
    profundidad[1] = 1
    orden = [1]
    for nodo in orden:                                 # BFS, O(n)
        for hijo in (izq[nodo], der[nodo]):
            if hijo != -1:
                profundidad[hijo] = profundidad[nodo] + 1
                orden.append(hijo)

    respuestas = []
    for k in queries:                                  # t consultas
        for nodo in range(1, n + 1):                   # O(n)
            if profundidad[nodo] % k == 0:
                izq[nodo], der[nodo] = der[nodo], izq[nodo]
        respuestas.append(inorder(izq, der))           # O(n)
    return respuestas


def main():
    datos = iter(map(int, sys.stdin.read().split()))
    n = next(datos)
    indexes = [(next(datos), next(datos)) for _ in range(n)]
    t = next(datos)
    queries = [next(datos) for _ in range(t)]
    for fila in swapNodes(indexes, queries):
        print(*fila)


if __name__ == "__main__":
    main()
