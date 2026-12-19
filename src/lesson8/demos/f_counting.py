"""F. Сортировка подсчётом. O(n + K) операций и памяти с учётом ответа."""


def counting_sort(a, trace=None):
    if not a:
        return []
    lo = min(a)
    k = max(a) - lo + 1
    # Для очень широкого диапазона не выделяем огромный массив.
    # Храним только ненулевые частоты и упорядочиваем различные ключи.
    if k > max(1024, 8 * len(a)):
        if trace:
            trace(f"Диапазон {k} слишком широк. Используем словарь частот.")
        counts = {}
        for x in a:
            counts[x] = counts.get(x, 0) + 1
        if trace:
            trace(f"Частоты {counts}")
        return [x for x in sorted(counts) for _ in range(counts[x])]

    count = [0] * k
    for x in a:
        count[x - lo] += 1
        if trace:
            trace(f"Число {x}, индекс {x - lo}. Частоты {count}")
    result = []
    for i, freq in enumerate(count):
        result.extend([i + lo] * freq)
        if trace and freq:
            trace(f"Добавили {i + lo} в количестве {freq}. Результат {result}")
    return result


def solve(read, trace=None):
    n = int(read())
    a = list(map(int, read().split())) if n else []
    return " ".join(map(str, counting_sort(a, trace)))


if __name__ == "__main__":
    print(solve(input))
