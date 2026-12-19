"""B. Алгоритм Кана с глубинами. Время и память O(n + m)."""

from collections import deque


def solve(read, trace=None):
    n, m = map(int, read().split())
    edges = [[] for _ in range(n + 1)]
    degree = [0] * (n + 1)
    for _ in range(m):
        u, v = map(int, read().split())
        edges[u].append(v)
        degree[v] += 1

    ready = deque(i for i in range(1, n + 1) if degree[i] == 0)
    depth = [1] * (n + 1)
    done = 0
    while ready:
        u = ready.popleft()
        done += 1
        if trace:
            trace(f"Работа {u} завершается в день {depth[u]}.")
        for v in edges[u]:
            # Каждый предшественник даёт нижнюю границу для дня работы v.
            depth[v] = max(depth[v], depth[u] + 1)
            degree[v] -= 1
            if trace:
                trace(f"  {u} -> {v}: глубина {depth[v]}, осталось зависимостей {degree[v]}")
            if degree[v] == 0:
                ready.append(v)
        if trace:
            trace(f"Очередь {list(ready)}")

    if done < n:
        if trace:
            trace(f"Выполнено {done} из {n}. Оставшиеся зависимости содержат цикл.")
        return -1
    return max(depth)


if __name__ == "__main__":
    print(solve(input))
