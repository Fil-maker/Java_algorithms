"""
Задача 5. Затухающий и взрывающийся градиент в глубокой сети.

Backward через слой h = f(W x) умножает градиент на W^T и на f'(z):
    dx = W^T (dh * f'(z))
В сети из L слоёв таких множителей L штук. Если каждый в среднем
уменьшает градиент — у первых слоёв он почти ноль (затухание),
если увеличивает — улетает в бесконечность (взрыв).

    sigmoid'(z) <= 0.25 — каждый слой гасит градиент минимум в 4 раза
                          (если веса не компенсируют): 0.25^10 ≈ 1e-6
    ReLU'(z) = 1 при z > 0 — сама активация градиент не гасит

Что сравниваем: 10 слоёв по 64 нейрона, одни и те же входы, разные
активации и масштаб начальных весов (std):
    Xavier: std = sqrt(1 / n)      He: std = sqrt(2 / n)
"""
import math
import random

WIDTH = 64
DEPTH = 10
BATCH = 16

ACT = {
    # имя: (f, f' через уже посчитанный выход a)
    "sigmoid": (lambda z: 1 / (1 + math.exp(-z)), lambda a: a * (1 - a)),
    "tanh": (math.tanh, lambda a: 1 - a * a),
    "relu": (lambda z: max(0.0, z), lambda a: 1.0 if a > 0 else 0.0),
}


def matvec(W, x):
    return [sum(w * xi for w, xi in zip(row, x)) for row in W]


def matTvec(W, g):
    """W^T g без явного транспонирования."""
    out = [0.0] * len(W[0])
    for row, gj in zip(W, g):
        for i, w in enumerate(row):
            out[i] += w * gj
    return out


def norm(v):
    return math.sqrt(sum(t * t for t in v))


def grad_norms(act, std, seed=0):
    """Средняя по батчу норма dL/dh_l для каждого слоя l = 1..DEPTH."""
    rnd = random.Random(seed)
    f, df = ACT[act]
    Ws = [[[rnd.gauss(0, std) for _ in range(WIDTH)] for _ in range(WIDTH)]
          for _ in range(DEPTH)]
    sums = [0.0] * DEPTH
    for _ in range(BATCH):
        x = [rnd.gauss(0, 1) for _ in range(WIDTH)]
        # forward: храним выход каждого слоя — память под активации
        acts = []
        for W in Ws:
            x = [f(z) for z in matvec(W, x)]
            acts.append(x)
        # backward: пусть dL/d(выход сети) — случайный вектор единичной длины
        g = [rnd.gauss(0, 1) for _ in range(WIDTH)]
        s = norm(g)
        g = [t / s for t in g]
        for l in range(DEPTH - 1, -1, -1):
            sums[l] += norm(g)                       # dL/dh_l
            dz = [gi * df(a) for gi, a in zip(g, acts[l])]
            g = matTvec(Ws[l], dz)                   # dL/dh_{l-1}
    return [s / BATCH for s in sums]


CONFIGS = [
    ("sigmoid", "Xavier", math.sqrt(1 / WIDTH)),
    ("tanh", "0.01", 0.01),
    ("tanh", "Xavier", math.sqrt(1 / WIDTH)),
    ("relu", "He", math.sqrt(2 / WIDTH)),
    ("relu", "0.5", 0.5),
]


def main():
    print(f"Множитель sigmoid'(z) не больше 0.25: 0.25^{DEPTH} = {0.25 ** DEPTH:.1e}\n")
    print(f"Норма градиента ||dL/dh|| по слоям ({DEPTH} слоёв по {WIDTH}, у выхода = 1):")
    header = " | ".join(f"{a + ', ' + n:>15}" for a, n, _ in CONFIGS)
    print(f"  слой | {header}")
    table = [grad_norms(a, std) for a, _, std in CONFIGS]
    for l in range(DEPTH - 1, -1, -1):
        row = " | ".join(f"{col[l]:15.2e}" for col in table)
        print(f"  {l + 1:4} | {row}")
    print()
    for (a, n, _), col in zip(CONFIGS, table):
        ratio = col[0] / col[-1]
        print(f"  {a:7}, std {n:6}: первый слой получает {ratio:.1e} от градиента у выхода")


if __name__ == "__main__":
    main()
