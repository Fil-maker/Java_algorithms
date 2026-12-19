import sys

read = sys.stdin.buffer.readline
n, m, q = map(int, read().split())
prefix = [[0] * (m + 1)]
for _ in range(n):
    row = [0]
    total = 0
    for j, value in enumerate(map(int, read().split()), 1):
        total += value
        row.append(total + prefix[-1][j])
    prefix.append(row)
for _ in range(q):
    r, c, u, v = map(int, read().split())
    print(prefix[u][v] - prefix[r-1][v] - prefix[u][c-1] + prefix[r-1][c-1])
