def ratio(item):
    return item[1] / item[0]


def fractional_knapsack(items, capacity):
    items.sort(key=ratio, reverse=True)
    profit = 0
    for weight, value in items:
        if capacity == 0:
            break
        take = min(weight, capacity)
        profit += take * value / weight
        capacity -= take
        print("Weight taken:", take)
    return profit


def main():
    items = [(10, 60), (20, 100), (30, 120)]
    print("Maximum profit:", fractional_knapsack(items, 50))

main()

# THEORY
# Fractional knapsack: sort by value/weight, take highest ratio first. Fractions allowed. Time O(n log n), auxiliary space depends on sorting implementation. Example profit 240.
