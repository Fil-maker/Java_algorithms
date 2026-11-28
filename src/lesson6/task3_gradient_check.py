"""
Задача 3. Gradient check: проверяем свой backprop численно.

Сеть 2 -> 3 -> 1:
    z1 = W1 @ x + b1        (3 числа)
    h  = tanh(z1)
    y_hat = W2 @ h + b2     (1 число)
    L  = (y_hat - y)^2

Backward (матричный вид, всё поэлементно где нужно):
    dy_hat = 2 (y_hat - y)
    dW2[j] = dy_hat * h[j]            db2 = dy_hat
    dh[j]  = W2[j] * dy_hat           <- «транспонированная» W2
    dz1[j] = dh[j] * (1 - h[j]^2)     <- производная tanh
    dW1[j][i] = dz1[j] * x[i]         db1[j] = dz1[j]

Численно: для КАЖДОГО параметра θ считаем (L(θ + h) - L(θ - h)) / 2h.
Это 2 forward на параметр — для 13 параметров нормально, для 10^8 нет.
Поэтому численный градиент — только для проверки, а учим через backprop.

Относительная ошибка  |a - n| / (|a| + |n|):
    < 1e-7  отлично,   1e-7 .. 1e-4  подозрительно,   > 1e-4  есть ошибка
"""
import math
import random

X = [0.5, -1.2]
Y = 0.8


def init_params(seed=1):
    rnd = random.Random(seed)
    return {
        "W1": [[rnd.uniform(-1, 1) for _ in range(2)] for _ in range(3)],
        "b1": [rnd.uniform(-1, 1) for _ in range(3)],
        "W2": [rnd.uniform(-1, 1) for _ in range(3)],
        "b2": rnd.uniform(-1, 1),
    }


def forward(p, x=X):
    z1 = [sum(p["W1"][j][i] * x[i] for i in range(2)) + p["b1"][j] for j in range(3)]
    h = [math.tanh(z) for z in z1]
    y_hat = sum(p["W2"][j] * h[j] for j in range(3)) + p["b2"]
    return y_hat, h


def loss(p):
    y_hat, _ = forward(p)
    return (y_hat - Y) ** 2


def backward(p, x=X, y=Y, forget_tanh=False):
    y_hat, h = forward(p, x)          # h сохранили на forward
    d_yhat = 2 * (y_hat - y)
    g = {"W2": [d_yhat * h[j] for j in range(3)], "b2": d_yhat}
    dh = [p["W2"][j] * d_yhat for j in range(3)]
    if forget_tanh:                   # типичная ошибка: пропустили звено цепи
        dz1 = dh
    else:
        dz1 = [dh[j] * (1 - h[j] ** 2) for j in range(3)]
    g["W1"] = [[dz1[j] * x[i] for i in range(2)] for j in range(3)]
    g["b1"] = dz1
    return g


# --- служебное: перебрать все параметры по «адресам», чтобы их сдвигать
def addresses(p):
    for j in range(3):
        for i in range(2):
            yield f"W1[{j}][{i}]", ("W1", j, i)
    for j in range(3):
        yield f"b1[{j}]", ("b1", j)
    for j in range(3):
        yield f"W2[{j}]", ("W2", j)
    yield "b2", ("b2",)


def get(d, key):
    for k in key[:-1]:
        d = d[k]
    return d[key[-1]]


def put(d, key, value):
    for k in key[:-1]:
        d = d[k]
    d[key[-1]] = value


def numeric(p, key, h=1e-5):
    old = get(p, key)
    put(p, key, old + h)
    lp = loss(p)
    put(p, key, old - h)
    lm = loss(p)
    put(p, key, old)
    return (lp - lm) / (2 * h)


def rel_error(a, n):
    return abs(a - n) / max(abs(a) + abs(n), 1e-12)


def report(p, g, title):
    print(title)
    print(f"  {'параметр':9} | {'backprop':>10} | {'численно':>10} | отн. ошибка")
    worst = 0.0
    for name, key in addresses(p):
        a, n = get(g, key), numeric(p, key)
        e = rel_error(a, n)
        worst = max(worst, e)
        mark = "" if e < 1e-4 else "  <-- !"
        print(f"  {name:9} | {a:10.6f} | {n:10.6f} | {e:.1e}{mark}")
    print(f"  максимальная ошибка: {worst:.1e}\n")


def step_size_study(p):
    print("Какой шаг h брать для численной производной? (параметр W1[0][0])")
    key = ("W1", 0, 0)
    exact = get(backward(p), key)
    for h in [1e-1, 1e-3, 1e-5, 1e-7, 1e-9, 1e-11, 1e-13]:
        e = rel_error(exact, numeric(p, key, h))
        print(f"  h = {h:.0e}:  отн. ошибка {e:.1e}")
    print("  большой h — грубая аппроксимация, слишком маленький — ошибки округления float")


def main():
    p = init_params()
    print(f"x = {X}, y = {Y}, L = {loss(p):.6f}\n")
    report(p, backward(p), "Правильный backward:")
    report(p, backward(p, forget_tanh=True), "Backward без (1 - h^2) — забыли производную tanh:")
    step_size_study(p)


if __name__ == "__main__":
    main()
