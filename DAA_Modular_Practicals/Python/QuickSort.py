import random


def partition(a, low, high):
    pivot = a[high]
    i = low
    for j in range(low, high):
        if a[j] <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[high] = a[high], a[i]
    return i


def quicksort(a, low, high, randomized=False):
    if low >= high:
        return
    if randomized:
        p = random.randint(low, high)
        a[p], a[high] = a[high], a[p]
    p = partition(a, low, high)
    quicksort(a, low, p-1, randomized)
    quicksort(a, p+1, high, randomized)


def main():
    a = [8, 3, 1, 7, 4]
    b = a.copy()
    quicksort(a, 0, len(a)-1)
    quicksort(b, 0, len(b)-1, True)
    print("Deterministic:", a)
    print("Randomized:", b)

main()

# THEORY
# Quicksort: partition around pivot, then recursively sort both sides. Deterministic uses last element; randomized selects random pivot. Average/expected O(n log n), worst O(n^2). Stack average O(log n), worst O(n).
