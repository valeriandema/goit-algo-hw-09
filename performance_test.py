"""
Скрипт для порівняння продуктивності жадібного алгоритму та
алгоритму динамічного програмування.
"""

import time

from assignment1 import find_coins_greedy
from assignment2 import find_min_coins


def measure_time(func, amount, iterations=100):
    """
    Вимірює середній час виконання функції.

    Args:
        func: Функція для тестування
        amount: Сума для обчислення
        iterations: Кількість ітерацій для усереднення

    Returns:
        Середній час виконання в секундах
    """
    times = []
    for _ in range(iterations):
        start = time.perf_counter()
        func(amount)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times)


def compare_algorithms(test_amounts):
    """
    Порівнює продуктивність обох алгоритмів на різних сумах.

    Args:
        test_amounts: Список сум для тестування
    """
    print("=" * 80)
    header = f"{'Сума':<15} {'Жадібний (сек)':<20} {'ДП (сек)':<20}"
    print(header)
    print("=" * 80)

    results = []

    for amount in test_amounts:
        greedy_time = measure_time(find_coins_greedy, amount)
        dp_time = measure_time(find_min_coins, amount)

        results.append(
            {
                "amount": amount,
                "greedy_time": greedy_time,
                "dp_time": dp_time,
            }
        )

        row = f"{amount:<15} {greedy_time:<20.9f} {dp_time:<20.9f}"
        print(row)

    print("=" * 80)
    return results


if __name__ == "__main__":
    # Тестові суми: від малих до великих
    test_amounts = [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000]

    print("\nПорівняння продуктивності алгоритмів")
    print("(середній час з 100 ітерацій для кожної суми)\n")

    compare_algorithms(test_amounts)
