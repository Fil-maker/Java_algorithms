"""A. Последняя запись. После чтения массива поиск занимает O(log n)."""


def solve(read, trace=None):
    n, x = map(int, read().split())
    a = list(map(int, read().split()))
    left, right = 0, n
    # До left все значения <= x, начиная с right все значения > x.
    while left < right:
        mid = (left + right) // 2
        if trace:
            trace(f"[{left}, {right})  a[{mid}] = {a[mid]}, x = {x}")
        if a[mid] <= x:
            left = mid + 1
        else:
            right = mid

    # Позиция с единицы равна индексу последнего совпадения плюс один.
    if trace:
        trace(f"Граница {left}. Проверяем элемент слева, если он есть.")
    return left if left > 0 and a[left - 1] == x else -1


if __name__ == "__main__":
    print(solve(input))
