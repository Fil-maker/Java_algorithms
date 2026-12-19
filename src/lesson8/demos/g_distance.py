"""G. Расстояние Левенштейна. Таблица из (n + 1)(m + 1) ячеек."""


def distance(a, b, trace=None):
    n, m = len(a), len(b)
    dp = [list(range(m + 1))]
    if trace:
        trace(f"Столбцы: ∅ и буквы строки {b!r}")
        trace(f"∅  {dp[0]}")
    for i in range(1, n + 1):
        dp.append([i] + [0] * m)
        for j in range(1, m + 1):
            cost = int(a[i - 1] != b[j - 1])
            dp[i][j] = min(
                dp[i - 1][j] + 1,         # удалить
                dp[i][j - 1] + 1,         # вставить
                dp[i - 1][j - 1] + cost,  # заменить или оставить
            )
        if trace:
            trace(f"{a[:i]}  {dp[i]}")
    return dp[n][m]


def solve(read, trace=None):
    # Пробелы внутри строк и на их границах тоже участвуют в сравнении.
    return distance(read().rstrip("\r\n"), read().rstrip("\r\n"), trace)


if __name__ == "__main__":
    print(solve(input))
