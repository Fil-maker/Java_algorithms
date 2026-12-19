MOD = 1_000_000_007

def multiply(left, right):
    cols = list(zip(*right))
    return [[sum(x*y for x, y in zip(row, col)) % MOD for col in cols] for row in left]

n, k, s, t = map(int, input().split())
power = [list(map(int, input().split())) for _ in range(n)]
counts = [[int(j == s-1) for j in range(n)]]
while k:
    if k % 2:
        counts = multiply(counts, power)
    k //= 2
    if k:
        power = multiply(power, power)
print(counts[0][t-1])
