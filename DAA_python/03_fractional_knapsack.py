def fractional_knapsack(items, capacity):
    # Each item is (weight, profit).
    items = sorted(items, key=lambda x: x[1] / x[0], reverse=True)
    profit = 0.0
    for weight, value in items:
        if capacity == 0:
            break
        taken = min(weight, capacity)
        fraction = taken / weight
        profit += fraction * value
        capacity -= taken
        print(f"Weight {weight}, fraction taken: {fraction:.2f}")
    return profit

items = [(10, 60), (20, 100), (30, 120)]
capacity = 50
print("Maximum profit:", fractional_knapsack(items, capacity))
# O(n log n) time, O(n) auxiliary space for sorted list.
