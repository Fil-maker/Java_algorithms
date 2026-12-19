m, k, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]
b = [list(map(int, input().split())) for _ in range(k)]

for row in a:
    result = []
    for j in range(n):
        result.append(sum(row[r] * b[r][j] for r in range(k)))
    print(*result)
