"""D. Неограниченный размен. O(kS) операций и O(S) памяти для таблицы."""


def min_coins(coins, amount, trace=None):
    # При положительных номиналах ни один ответ не превышает amount.
    inf = amount + 1
    dp = [0] + [inf] * amount
    for s in range(1, amount + 1):
        for c in coins:
            if c <= s:
                dp[s] = min(dp[s], dp[s - c] + 1)
        if trace:
            row = [str(x) if x != inf else "∞" for x in dp[:s + 1]]
            trace(f"Сумма {s}. dp = [{', '.join(row)}]")
    return -1 if dp[amount] == inf else dp[amount]


def solve(read, trace=None):
    k, amount = map(int, read().split())
    coins = list(map(int, read().split())) if k else []
    return min_coins(coins, amount, trace)


if __name__ == "__main__":
    print(solve(input))
