from math import sqrt

fields = input().split()
n = int(fields[0])
eta, rho, epsilon = map(float, fields[1:])
p = list(map(float, input().split()))
g = list(map(float, input().split()))
s = list(map(float, input().split()))

for i in range(n):
    s[i] = rho * s[i] + (1 - rho) * g[i] * g[i]
    p[i] -= eta * g[i] / (sqrt(s[i]) + epsilon)

print(*p)
print(*s)
