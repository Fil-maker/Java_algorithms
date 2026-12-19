"""E. Краскал. Сортировка O(m log m), память O(n + m)."""


class DSU:
    """Сжатие путей и объединение по размеру компоненты."""

    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.size = [1] * (n + 1)

    def find(self, u):
        while self.parent[u] != u:
            self.parent[u] = self.parent[self.parent[u]]
            u = self.parent[u]
        return u

    def isConnected(self, u, v):
        return self.find(u) == self.find(v)

    def union(self, u, v):
        a, b = self.find(u), self.find(v)
        if a == b:
            return
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]


def kruskal(n, edges, dsu, trace=None):
    total = used = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.isConnected(u, v):
            if trace:
                trace(f"{u}–{v} (вес {w}): пропускаем, получится цикл.")
            continue
        dsu.union(u, v)
        total += w
        used += 1
        if trace:
            trace(f"{u}–{v} (вес {w}): берём. Компонент {n - used}, общий вес {total}.")
        if used == n - 1:
            break
    if used != n - 1 and trace:
        trace("Граф несвязный. Построен только лес.")
    return total if used == n - 1 else -1


def solve(read, trace=None):
    n, m = map(int, read().split())
    edges = [tuple(map(int, read().split())) for _ in range(m)]
    return kruskal(n, edges, DSU(n), trace)


if __name__ == "__main__":
    print(solve(input))
