MOD = 1009

def blocks(n):
    rows = [list(map(int, input().split())) for _ in range(n)]
    h = n // 2
    return [[row[c:c+h] for row in rows[r:r+h]] for r in (0,h) for c in (0,h)]

def add(a, b, sign=1):
    return [[(x + sign*y) % MOD for x,y in zip(u,v)] for u,v in zip(a,b)]

def sub(a,b):
    return add(a,b,-1)

def mul(a,b):
    cols = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) % MOD for col in cols] for row in a]

n = int(input())
a,b,c,d = blocks(n)
e,f,g,h = blocks(n)
m1 = mul(add(a,d),add(e,h))
m2 = mul(add(c,d),e)
m3 = mul(a,sub(f,h))
m4 = mul(d,sub(g,e))
m5 = mul(add(a,b),h)
m6 = mul(sub(c,a),add(e,f))
m7 = mul(sub(b,d),add(g,h))
for block in (m1,m2,m3,m4,m5,m6,m7):
    for row in block:
        print(*row)
top = add(sub(add(m1,m4),m5),m7), add(m3,m5)
bottom = add(m2,m4), add(add(sub(m1,m2),m3),m6)
for left,right in (top,bottom):
    for u,v in zip(left,right):
        print(*u,*v)
