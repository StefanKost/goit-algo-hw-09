# goit-algo-hw-09
Greedy algorithms and dynamic programming

## Complexity
| Algorithm           | Time Complexity  | Space Complexity |
|---------------------|------------------|------------------|
| Greedy              | O(n)             | O(n)             |
| Dynamic Programming | O(amount × n)    | O(amount)        |
- `n` is the number of coin denominators
- `amount` is the total amount

## Run
```bash
python find_coins.py
```

![Results](https://github.com/user-attachments/assets/59781ea9-8720-4287-9b96-33d979cc0b4f)

## Performance Results
| Amount | Greedy  | Dynamic | Ratio   |
|--------|---------|---------|---------|
| 158    | 0.0003s | 0.05s   | 172x    |
| 1157   | 0.0003s | 0.40s   | 1424x   |
| 4321   | 0.0003s | 1.55s   | 5650x   |
| 13234  | 0.0004s | 4.88s   | 14059x  |
| 112114 | 0.0003s | 137.51s | 152795x |


## Conclusions
### Time Efficiency
- The **Greedy algorithm** runs in linear time with respect to the number of coin types, `O(n)`, because it checks each denomination only once, independent of the total amount.
- **Dynamic programming** scales with both the amount and the number of coins, `O(amount × n)`, since it computes the optimal solution for every intermediate value from 1 up to the target amount.
- For very large sums, dynamic programming can be hundreds of thousands of times slower than greedy.

### Solution Accuracy
With the coin set `[50, 25, 10, 5, 2, 1]`, both algorithms yield the same results. This set is a `canonical` system, meaning the greedy approach always produces the minimum number of coins.

## Choosing the Right Algorithm
### Greedy Algorithm:
- Works perfectly for canonical coin systems.
- Highly efficient, even for large amounts.
- Simple to implement, with `O(n)` complexity.
- Ideal when speed is more important than supporting unusual coin sets.

### Dynamic Programming:
- Guarantees the optimal solution for any coin system, canonical or not.
- Necessary for non-standard sets (e.g., `[1, 3, 4]` for amount 6: greedy gives 3 coins (4, 1, 1) but DP gives 2 coins (3, 3)).
- Higher memory and time demands: `O(amount × n)` and `O(amount)`.
- Best suited for smaller amounts or when correctness is critical for arbitrary coins.

### Summary:
For standard coin denominations `[50, 25, 10, 5, 2, 1]`, the **Greedy algorithm** is preferred due to its simplicity and extremely fast execution, while still producing the same results as dynamic programming.
