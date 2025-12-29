def find_min_coins(amount):
    """
    Динамічне програмування для визначення оптимального способу видачі решти.

    Args:
        amount: Сума, яку потрібно видати покупцеві

    Returns:
        Словник із номіналами монет та їх кількістю для досягнення заданої суми
    """
    coins = [50, 25, 10, 5, 2, 1]

    # dp[i] - мінімальна кількість монет для суми i
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    # Відстежуємо, яка монета була використана для кожної суми
    coin_used = [0] * (amount + 1)

    # Заповнюємо таблицю динамічного програмування
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                coin_used[i] = coin

    # Відновлюємо рішення
    result = {}
    current = amount
    while current > 0:
        coin = coin_used[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


if __name__ == "__main__":
    print(f"113: {find_min_coins(113)}")
    print(f"49: {find_min_coins(49)}")
