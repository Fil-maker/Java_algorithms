eta = float(input())
p = list(map(float, input().split()))

p[0] -= eta * 200 * p[0]
p[1] -= eta * 2 * p[1]

print(*p)
