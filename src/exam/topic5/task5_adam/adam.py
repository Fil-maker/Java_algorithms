from math import sqrt

fields = input().split()
n = int(fields[0])
t = int(fields[1])
eta, beta1, beta2, epsilon = map(float, fields[2:])
p = list(map(float, input().split()))
g = list(map(float, input().split()))
m = list(map(float, input().split()))
v = list(map(float, input().split()))

for i in range(n):
    m[i] = beta1 * m[i] + (1 - beta1) * g[i]
    v[i] = beta2 * v[i] + (1 - beta2) * g[i] * g[i]
    mHat = m[i] / (1 - pow(beta1, t))
    vHat = v[i] / (1 - pow(beta2, t))
    p[i] -= eta * mHat / (sqrt(vHat) + epsilon)

print(*p)
print(*m)
print(*v)
