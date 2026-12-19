eta, beta = map(float, input().split())
p = list(map(float, input().split()))
v = list(map(float, input().split()))

for i in range(2):
    q = p[i] - eta * beta * v[i]
    g = 2 * q
    v[i] = beta * v[i] + g
    p[i] -= eta * v[i]

print(*p)
print(*v)
