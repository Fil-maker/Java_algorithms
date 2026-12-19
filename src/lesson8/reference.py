import sys

read = sys.stdin.readline


def last():
    n, x = map(int, read().split())
    a = list(map(int, read().split()))
    left, right = 0, n
    while left < right:
        mid = (left + right) // 2
        if a[mid] <= x:
            left = mid + 1
        else:
            right = mid
    print(left if left and a[left - 1] == x else -1)


def days():
    from collections import deque
    n, m = map(int, read().split())
    edges = [[] for _ in range(n + 1)]
    degree = [0] * (n + 1)
    for _ in range(m):
        u, v = map(int, read().split())
        edges[u].append(v)
        degree[v] += 1
    ready = deque(i for i in range(1, n + 1) if degree[i] == 0)
    day = done = 0
    while ready:
        day += 1
        for _ in range(len(ready)):
            u = ready.popleft()
            done += 1
            for v in edges[u]:
                degree[v] -= 1
                if degree[v] == 0:
                    ready.append(v)
    print(day if done == n else -1)


def pack():
    n, capacity = map(int, read().split())
    dp = [0] * (capacity + 1)
    for _ in range(n):
        w, v = map(int, read().split())
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    print(dp[-1], dp.index(dp[-1]))


if __name__ == '__main__':
    dict(A=last, B=days, C=pack)[sys.argv[1]]()
