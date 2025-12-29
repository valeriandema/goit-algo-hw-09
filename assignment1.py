def find_coins_greedy(amount):
    """
    Жадібний алгоритм для визначення оптимального способу видачі решти.

    Args:
        amount: Сума, яку потрібно видати покупцеві

    Returns:
        Словник із кількістю монет кожного номіналу
    """
    coins = [50, 25, 10, 5, 2, 1]
    result = {}

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= count * coin

    return result


if __name__ == "__main__":
    print(f"113: {find_coins_greedy(113)}")
    print(f"49: {find_coins_greedy(49)}")
