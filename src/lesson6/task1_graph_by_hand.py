"""
Задача 1. Backprop на вычислительном графе — руками, узел за узлом.

Любая формула — это граф из простых узлов (+, *, sigmoid, ...).
Forward  (слева направо): считаем значения узлов.
Backward (справа налево): в каждом узле

    градиент входа = градиент выхода * локальная производная узла

Правила простых узлов:
    сложение  q = x + y   раздаёт градиент как есть:     dq/dx = 1,  dq/dy = 1
    умножение q = x * y   «меняет местами» входы:       dq/dx = y,  dq/dy = x
    ветвление (x используется дважды)  — градиенты от веток СКЛАДЫВАЮТСЯ

Каждый ответ сверяем с численной производной (центральная разность).
"""
import math


def numeric_grad(f, args, i, h=1e-6):
    """Численная производная f по аргументу номер i."""
    plus, minus = list(args), list(args)
    plus[i] += h
    minus[i] -= h
    return (f(*plus) - f(*minus)) / (2 * h)


def check(name, analytic, numeric):
    ok = "ok" if abs(analytic - numeric) < 1e-6 else "ОШИБКА"
    print(f"  {name:8} = {analytic:9.4f}   численно {numeric:9.4f}   {ok}")


# ---------------------------------------------------------------- пример A
def example_a():
    """f(x, y, z) = (x + y) * z"""
    x, y, z = -2.0, 5.0, -4.0
    print("A. f = (x + y) * z,   x = -2, y = 5, z = -4")

    # forward
    q = x + y                 # 3
    f = q * z                 # -12
    print(f"  forward:  q = x + y = {q},  f = q * z = {f}")

    # backward: начинаем с df/df = 1
    df = 1.0
    dq = z * df               # умножение: градиент q = «другой» вход
    dz = q * df
    dx = 1.0 * dq             # сложение: раздаём как есть
    dy = 1.0 * dq

    fn = lambda x, y, z: (x + y) * z
    check("df/dx", dx, numeric_grad(fn, [x, y, z], 0))
    check("df/dy", dy, numeric_grad(fn, [x, y, z], 1))
    check("df/dz", dz, numeric_grad(fn, [x, y, z], 2))


# ---------------------------------------------------------------- пример B
def sigmoid(t):
    return 1 / (1 + math.exp(-t))


def example_b():
    """Нейрон: a = sigmoid(w1*x1 + w2*x2 + b)"""
    w1, w2, b = 0.5, -1.0, 0.5
    x1, x2 = 2.0, 1.0
    print("\nB. нейрон a = sigmoid(w1*x1 + w2*x2 + b),  w = (0.5, -1), b = 0.5, x = (2, 1)")

    # forward — запоминаем промежуточные значения, они понадобятся на backward
    p1 = w1 * x1              # 1.0
    p2 = w2 * x2              # -1.0
    z = p1 + p2 + b           # 0.5
    a = sigmoid(z)            # 0.6225
    print(f"  forward:  z = {z},  a = sigmoid(z) = {a:.4f}")

    # backward
    da = 1.0
    dz = a * (1 - a) * da     # sigmoid'(z) = a(1 - a): берём сохранённое a
    print(f"  backward: da/dz = a(1 - a) = {dz:.4f}")
    dp1 = dp2 = db = dz       # сложение раздаёт dz всем трём слагаемым
    dw1, dx1 = x1 * dp1, w1 * dp1
    dw2, dx2 = x2 * dp2, w2 * dp2

    fn = lambda w1, w2, b, x1, x2: sigmoid(w1 * x1 + w2 * x2 + b)
    args = [w1, w2, b, x1, x2]
    for i, (name, val) in enumerate([("da/dw1", dw1), ("da/dw2", dw2), ("da/db", db),
                                     ("da/dx1", dx1), ("da/dx2", dx2)]):
        check(name, val, numeric_grad(fn, args, i))


# ---------------------------------------------------------------- пример C
def example_c():
    """Ветвление: f = x * y + x   (x идёт в две ветки)"""
    x, y = 3.0, -2.0
    print("\nC. f = x * y + x,   x = 3, y = -2   (x используется дважды)")

    p = x * y                 # -6
    f = p + x                 # -3
    print(f"  forward:  p = x * y = {p},  f = p + x = {f}")

    df = 1.0
    dp = df                   # из сложения
    dx_branch1 = y * dp       # ветка через умножение: -2
    dx_branch2 = df           # ветка напрямую в сложение: 1
    dx = dx_branch1 + dx_branch2
    dy = x * dp
    print(f"  ветки:    {dx_branch1} (через x*y) + {dx_branch2} (напрямую) = {dx}")

    fn = lambda x, y: x * y + x
    check("df/dx", dx, numeric_grad(fn, [x, y], 0))
    check("df/dy", dy, numeric_grad(fn, [x, y], 1))
    wrong = dx_branch1        # «забыли» вторую ветку
    print(f"  если забыть сложить ветки: df/dx = {wrong} — неверно")


def main():
    example_a()
    example_b()
    example_c()


if __name__ == "__main__":
    main()
