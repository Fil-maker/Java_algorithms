m, k, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]
columns = list(zip(*(list(map(int, input().split())) for _ in range(k))))
for row in a:
    print(*(sum(x*y for x, y in zip(row, col)) for col in columns))
