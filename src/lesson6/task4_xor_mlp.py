"""
Задача 4. XOR: один нейрон не справляется, сеть со скрытым слоем — да.

На практике 5 один нейрон выучил OR. XOR (1 только когда входы разные)
одной прямой не разделить — нужен скрытый слой.

Сеть 2 -> H -> 1, везде sigmoid, ошибка L = sum (a2 - y)^2 по 4 примерам:
    forward                         backward (delta = dL/dz)
    z1 = W1 x + b1,  a1 = σ(z1)     d2 = 2(a2 - y) · a2(1 - a2)
    z2 = W2 a1 + b2, a2 = σ(z2)     dW2 += d2 · a1,      db2 += d2
                                    d1 = (W2ᵀ d2) · a1(1 - a1)
                                    dW1 += d1 · xᵀ,      db1 += d1

Ошибка «течёт» назад: d1 получается из d2 через те же веса W2, только
транспонированные. Это и есть обратное распространение ошибки.
"""
import math
import random

DATA = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]   # XOR


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


# ------------------------------------------------------------ один нейрон
def train_single_neuron(lr=1.0, epochs=5000):
    w1 = w2 = b = 0.0
    for _ in range(epochs):
        g1 = g2 = gb = 0.0
        for (x1, x2), y in DATA:
            a = sigmoid(w1 * x1 + w2 * x2 + b)
            delta = 2 * (a - y) * a * (1 - a)
            g1 += delta * x1
            g2 += delta * x2
            gb += delta
        w1, w2, b = w1 - lr * g1, w2 - lr * g2, b - lr * gb
    return [sigmoid(w1 * x1 + w2 * x2 + b) for (x1, x2), _ in DATA]


# ------------------------------------------------------- сеть 2 -> H -> 1
def init(hidden, seed):
    rnd = random.Random(seed)
    return {
        "W1": [[rnd.uniform(-1, 1) for _ in range(2)] for _ in range(hidden)],
        "b1": [0.0] * hidden,
        "W2": [rnd.uniform(-1, 1) for _ in range(hidden)],
        "b2": 0.0,
    }


def forward(p, x):
    a1 = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b)
          for row, b in zip(p["W1"], p["b1"])]
    a2 = sigmoid(sum(w * a for w, a in zip(p["W2"], a1)) + p["b2"])
    return a1, a2


def train_mlp(hidden=3, lr=2.0, epochs=5000, seed=0, log_every=500):
    p = init(hidden, seed)
    H = hidden
    history = []
    for epoch in range(epochs + 1):
        gW1 = [[0.0, 0.0] for _ in range(H)]
        gb1 = [0.0] * H
        gW2 = [0.0] * H
        gb2 = 0.0
        total = 0.0
        for x, y in DATA:
            # forward — сохраняем a1 и a2 для backward
            a1, a2 = forward(p, x)
            total += (a2 - y) ** 2
            # backward: выходной слой
            d2 = 2 * (a2 - y) * a2 * (1 - a2)
            for j in range(H):
                gW2[j] += d2 * a1[j]
            gb2 += d2
            # backward: скрытый слой — ошибка приходит через W2
            for j in range(H):
                d1 = p["W2"][j] * d2 * a1[j] * (1 - a1[j])
                gW1[j][0] += d1 * x[0]
                gW1[j][1] += d1 * x[1]
                gb1[j] += d1
        if epoch % log_every == 0:
            history.append((epoch, total))
        if epoch == epochs:
            break
        # шаг градиентного спуска
        for j in range(H):
            p["W1"][j][0] -= lr * gW1[j][0]
            p["W1"][j][1] -= lr * gW1[j][1]
            p["b1"][j] -= lr * gb1[j]
            p["W2"][j] -= lr * gW2[j]
        p["b2"] -= lr * gb2
    return p, history


def main():
    print("Один нейрон, 5000 эпох:")
    for ((x1, x2), y), a in zip(DATA, train_single_neuron()):
        print(f"  {x1} XOR {x2} = {y}   нейрон: {a:.3f}")
    print("  -> все ответы около 0.5: прямой XOR не разделить\n")

    p, history = train_mlp()
    print("Сеть 2 -> 3 -> 1:")
    for epoch, total in history:
        print(f"  эпоха {epoch:5}: ошибка = {total:.5f}")
    print()
    for (x1, x2), y in DATA:
        a1, a2 = forward(p, (x1, x2))
        hidden = ", ".join(f"{a:.2f}" for a in a1)
        print(f"  {x1} XOR {x2} = {y}   сеть: {a2:.3f}   скрытый слой: [{hidden}]")

    print("\nСколько из 20 случайных стартов выучили XOR (все ответы верны с запасом 0.1)?")
    for hidden in (2, 3, 4):
        ok = 0
        for seed in range(20):
            p, _ = train_mlp(hidden=hidden, seed=seed, log_every=10 ** 9)
            ok += all(abs(forward(p, x)[1] - y) < 0.1 for x, y in DATA)
        print(f"  H = {hidden}: {ok} из 20")


if __name__ == "__main__":
    main()
