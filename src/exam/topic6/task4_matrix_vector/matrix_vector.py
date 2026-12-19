m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]
x = list(map(int, input().split()))

print(*(sum(row[j] * x[j] for j in range(n)) for row in a))
