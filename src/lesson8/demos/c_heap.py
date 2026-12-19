"""C. Двоичная max-куча. ADD и POP за O(log n), MAX за O(1)."""


def add(h, x, trace=None):
    h.append(x)
    i = len(h) - 1
    while i > 0:
        parent = (i - 1) // 2
        if h[parent] >= h[i]:
            break
        h[parent], h[i] = h[i], h[parent]
        i = parent
        if trace:
            trace(f"  Просеивание вверх {h}")


def pop_max(h, trace=None):
    result = h[0]
    last = h.pop()
    if not h:
        return result

    h[0] = last
    i = 0
    while 2 * i + 1 < len(h):
        j = 2 * i + 1
        # Поднимаем большего из двух детей.
        if j + 1 < len(h) and h[j + 1] > h[j]:
            j += 1
        if h[i] >= h[j]:
            break
        h[i], h[j] = h[j], h[i]
        i = j
        if trace:
            trace(f"  Просеивание вниз {h}")
    return result


def solve(read, trace=None):
    h = []
    answers = []
    for _ in range(int(read())):
        command = read().split()
        if trace:
            trace(" ".join(command))
        if command[0] == "ADD":
            add(h, int(command[1]), trace)
        elif command[0] == "MAX":
            answers.append(str(h[0]))
        elif command[0] == "POP":
            answers.append(str(pop_max(h, trace)))
        if trace:
            trace(f"  Куча {h}")
    return "\n".join(answers)


if __name__ == "__main__":
    answer = solve(input)
    if answer:
        print(answer)
