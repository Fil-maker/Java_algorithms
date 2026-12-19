m, n = map(int, input().split())
r = [list(map(int, input().split())) for _ in range(m)]
g = [list(map(int, input().split())) for _ in range(m)]
b = [list(map(int, input().split())) for _ in range(m)]

for i in range(m):
    print(*(0.299 * r[i][j] + 0.587 * g[i][j] + 0.114 * b[i][j] for j in range(n)))
