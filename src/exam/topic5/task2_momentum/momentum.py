fields = input().split()
n = int(fields[0])
eta, beta = map(float, fields[1:])
p = list(map(float, input().split()))
g = list(map(float, input().split()))
v = list(map(float, input().split()))

for i in range(n):
    v[i] = beta * v[i] + g[i]
    p[i] -= eta * v[i]

print(*p)
print(*v)
