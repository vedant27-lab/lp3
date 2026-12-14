import random
import time


def partition(a, low, high, randomized):
    if randomized:
        p = random.randint(low, high)
        a[p], a[high] = a[high], a[p]
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i+1], a[high] = a[high], a[i+1]
    return i + 1


def quick_sort(a, low, high, randomized=False):
    if low < high:
        p = partition(a, low, high, randomized)
        quick_sort(a, low, p-1, randomized)
        quick_sort(a, p+1, high, randomized)

random.seed(42)
for label, data in [("Random", random.sample(range(10000), 500)),
                    ("Sorted", list(range(500))),
                    ("Reverse", list(range(499, -1, -1)))]:
    for randomized in (False, True):
        a = data.copy()
        start = time.perf_counter()
        quick_sort(a, 0, len(a)-1, randomized)
        elapsed = time.perf_counter() - start
        assert a == sorted(data)
        print(label, "Randomized" if randomized else "Deterministic",
              f"{elapsed*1000:.3f} ms")
# Best/average O(n log n), worst O(n^2) time.
# Randomized expected O(n log n) for distinct keys.
# Stack: O(log n) balanced/expected, O(n) worst.
