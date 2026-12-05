"""HackerRank - Minimum Average Waiting Time (Heaps).

https://www.hackerrank.com/challenges/minimum-average-waiting-time/problem
"""
import heapq
import sys


def minimumAverage(customers):
    pedidos = sorted(customers)        # por hora de llegada, O(n log n)
    n = len(pedidos)
    heap = []                          # (duracion, llegada)
    tiempo = 0
    espera_total = 0
    i = 0                              # siguiente pedido por llegar

    while i < n or heap:
        # Si no hay nada pendiente, saltar a la siguiente llegada
        if not heap and tiempo < pedidos[i][0]:
            tiempo = pedidos[i][0]

        # Meter al heap todos los que ya llegaron
        while i < n and pedidos[i][0] <= tiempo:
            llegada, duracion = pedidos[i]
            heapq.heappush(heap, (duracion, llegada))      # O(log n)
            i += 1

        # Atender el pedido mas corto
        duracion, llegada = heapq.heappop(heap)            # O(log n)
        tiempo += duracion
        espera_total += tiempo - llegada

    return espera_total // n


def main():
    datos = iter(map(int, sys.stdin.read().split()))
    n = next(datos)
    customers = [(next(datos), next(datos)) for _ in range(n)]
    print(minimumAverage(customers))


if __name__ == "__main__":
    main()
