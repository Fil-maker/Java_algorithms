m, n = map(int, input().split())

for channel in range(4):
    for _ in range(m):
        row = list(map(int, input().split()))
        if channel < 3:
            row = [255 - value for value in row]
        print(*row)
