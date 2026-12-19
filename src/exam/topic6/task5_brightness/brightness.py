m, n, delta = map(int, input().split())

for _ in range(3 * m):
    row = map(int, input().split())
    print(*(max(0, min(255, value + delta)) for value in row))
