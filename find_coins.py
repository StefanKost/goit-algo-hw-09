import timeit
from typing import Dict, List

COIN_DENOMINATIONS: List[int] = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount: int) -> Dict[int, int]:
    result = {}

    for coin in COIN_DENOMINATIONS:
        if amount >= coin:
            result[coin] = amount // coin
            amount %= coin

    return result


def find_min_coins(amount: int) -> Dict[int, int]:
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    last_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COIN_DENOMINATIONS:
            change = i - coin
            if change >= 0 and min_coins[change] + 1 < min_coins[i]:
                min_coins[i] = min_coins[change] + 1
                last_coin[i] = coin

    result: Dict[int, int] = {}
    while amount > 0:
        coin = last_coin[amount]
        result[coin] = result.get(coin, 0) + 1
        amount -= coin

    return result


def compare_algorithms(iterations: int = 1000):
    test_amounts = [158, 1157, 4321, 13234, 112114]

    print("\nCoin Change: Greedy vs Dynamic Programming")
    print("Coin denominations:", COIN_DENOMINATIONS, "\n")

    for amount in test_amounts:
        greedy_result = find_coins_greedy(amount)
        dynamic_result = find_min_coins(amount)

        greedy_time = timeit.timeit(
            lambda a=amount: find_coins_greedy(a),
            number=iterations
        )
        dynamic_time = timeit.timeit(
            lambda a=amount: find_min_coins(a),
            number=iterations
        )

        print(f"Amount: {amount}")
        print(f" -> Greedy:  {greedy_result} | coins: {sum(greedy_result.values())} | {greedy_time:.6f}s")
        print(f" -> Dynamic: {dynamic_result} | coins: {sum(dynamic_result.values())} | {dynamic_time:.6f}s")
        print(f" -> Ratio: {dynamic_time / greedy_time:.2f}x\n")


if __name__ == "__main__":
    test_amount = 158
    print(f"Amount {test_amount}:")
    print("Greedy algorithm:", find_coins_greedy(test_amount))
    print("Dynamic programming:", find_min_coins(test_amount))

    compare_algorithms()
