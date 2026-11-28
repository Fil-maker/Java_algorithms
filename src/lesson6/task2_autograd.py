"""
Задача 2. Свой autograd за 60 строк — как loss.backward() в PyTorch.

Value хранит число (data), его градиент (grad) и то, из каких узлов он
получен. Каждая операция при создании узла записывает функцию _backward:
как раздать градиент выхода своим входам (те же правила, что в задаче 1).

backward() у итогового узла:
  1. строит топологический порядок графа (сначала входы, потом выходы);
  2. ставит grad = 1 у результата;
  3. идёт по порядку в обратную сторону и вызывает _backward каждого узла.

Две ловушки, которые здесь видно:
  * градиенты нужно НАКАПЛИВАТЬ (+=), а не присваивать — иначе ветвление
    ломается (класс BuggyValue ниже);
  * повторный backward() добавляет градиент к старому — перед новым шагом
    его обнуляют (zero_grad, как optimizer.zero_grad() в PyTorch).
"""
import math


class Value:
    def __init__(self, data, parents=(), op=""):
        self.data = data
        self.grad = 0.0
        self._parents = parents
        self._backward = lambda: None
        self.op = op

    def __repr__(self):
        return f"Value({self.data:.4f}, grad={self.grad:.4f})"

    # ---- операции: forward + правило для backward
    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), "+")

        def _backward():
            self.grad += out.grad          # сложение раздаёт как есть
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), "*")

        def _backward():
            self.grad += other.data * out.grad   # умножение меняет местами
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def __pow__(self, k):                  # k — обычное число
        out = Value(self.data ** k, (self,), f"**{k}")

        def _backward():
            self.grad += k * self.data ** (k - 1) * out.grad
        out._backward = _backward
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,), "tanh")

        def _backward():
            self.grad += (1 - t * t) * out.grad  # используем сохранённое t
        out._backward = _backward
        return out

    def sigmoid(self):
        s = 1 / (1 + math.exp(-self.data))
        out = Value(s, (self,), "sigmoid")

        def _backward():
            self.grad += s * (1 - s) * out.grad
        out._backward = _backward
        return out

    # остальное выражаем через уже готовые операции
    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __radd__(self, other):
        return self + other

    def __rmul__(self, other):
        return self * other

    def backward(self):
        order, seen = [], set()

        def visit(node):                   # DFS: узел попадает в список
            if node not in seen:           # после всех своих входов
                seen.add(node)
                for p in node._parents:
                    visit(p)
                order.append(node)
        visit(self)

        self.grad = 1.0
        for node in reversed(order):
            node._backward()


class BuggyValue(Value):
    """Сложение с ошибкой: градиент ПРИСВАИВАЕТСЯ, а не накапливается."""

    def __add__(self, other):
        other = other if isinstance(other, Value) else BuggyValue(other)
        out = BuggyValue(self.data + other.data, (self, other), "+")

        def _backward():
            self.grad = out.grad           # было +=
            other.grad = out.grad
        out._backward = _backward
        return out


def numeric_grad(f, args, i, h=1e-6):
    plus, minus = list(args), list(args)
    plus[i] += h
    minus[i] -= h
    return (f(*plus) - f(*minus)) / (2 * h)


def demo_task1():
    print("1. Те же примеры, что в задаче 1, но градиенты считает Value")
    x, y, z = Value(-2.0), Value(5.0), Value(-4.0)
    f = (x + y) * z
    f.backward()
    print(f"   f = (x + y) * z = {f.data}:  df/dx = {x.grad}, df/dy = {y.grad}, df/dz = {z.grad}")

    x, y = Value(3.0), Value(-2.0)
    f = x * y + x
    f.backward()
    print(f"   f = x * y + x = {f.data}:   df/dx = {x.grad}, df/dy = {y.grad}")


def demo_neuron():
    print("\n2. Нейрон с tanh: сверяем с численной производной")
    vals = [0.5, -1.0, 0.5, 2.0, 1.0]           # w1, w2, b, x1, x2
    w1, w2, b, x1, x2 = [Value(v) for v in vals]
    a = (w1 * x1 + w2 * x2 + b).tanh()
    a.backward()
    fn = lambda w1, w2, b, x1, x2: math.tanh(w1 * x1 + w2 * x2 + b)
    for i, (name, node) in enumerate(zip(["w1", "w2", "b", "x1", "x2"], [w1, w2, b, x1, x2])):
        num = numeric_grad(fn, vals, i)
        print(f"   da/d{name:2} = {node.grad:8.4f}   численно {num:8.4f}")


def demo_bugs():
    print("\n3. Ловушки")
    a = Value(3.0)
    (a + a).backward()
    print(f"   Value:      f = a + a, df/da = {a.grad}   (верно: 2)")
    a = BuggyValue(3.0)
    (a + a).backward()
    print(f"   BuggyValue: f = a + a, df/da = {a.grad}   (= вместо += потеряло ветку)")

    x = Value(2.0)
    f = x * x                     # df/dx = 2x = 4
    f.backward()
    first = x.grad
    f.backward()                  # второй раз без обнуления
    print(f"   f = x * x при x = 2: после 1-го backward grad = {first}, после 2-го = {x.grad}")
    print("   -> перед каждым шагом обучения градиенты обнуляем (zero_grad)")


def demo_regression():
    """Регрессия из практики 5, но производные не выводим руками."""
    print("\n4. Регрессия y = A*x + B из практики 5 — градиенты считает autograd")
    xs = [1, 3, 5, 7, 9]
    ys = [4.5, 5.0, 12.0, 13.0, 20.0]
    A, B = Value(0.0), Value(0.0)
    lr = 0.01
    for step in range(5001):
        loss = sum(((A * x + B) - y) ** 2 for x, y in zip(xs, ys)) * (1 / len(xs))
        A.grad = B.grad = 0.0             # zero_grad
        loss.backward()
        if step in (0, 10, 100, 1000, 5000):
            print(f"   шаг {step:4}: A = {A.data:.4f},  B = {B.data:.4f},  loss = {loss.data:8.4f}")
        A.data -= lr * A.grad             # шаг GD
        B.data -= lr * B.grad
    print("   точный ответ из практики 5: A = 1.95, B = 1.15")


def main():
    demo_task1()
    demo_neuron()
    demo_bugs()
    demo_regression()


if __name__ == "__main__":
    main()
