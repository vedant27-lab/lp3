def iterative(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print()


def fib(n):
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)

n = int(input("Number of terms (0-30): "))
if 0 <= n <= 30:
    print("Iterative:")
    iterative(n)
    print("Recursive:")
    print(*(fib(i) for i in range(n)))
else:
    print("Enter a number from 0 to 30.")
# Iterative: O(n) time, O(1) auxiliary space.
# Recursive: O(2^n) time upper bound, O(n) stack.
