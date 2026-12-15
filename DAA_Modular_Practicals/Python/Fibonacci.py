def fib_recursive(n):
    # Base cases stop recursion
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)


def fib_iterative(n):
    a, b = 0, 1
    for i in range(n):
        a, b = b, a+b
    return a


def main():
    n = 10
    print("Recursive series:", [fib_recursive(i) for i in range(n)])
    print("Iterative series:", [fib_iterative(i) for i in range(n)])


main()

# THEORY
# Fibonacci: each term is the sum of the previous two. Base cases F(0)=0, F(1)=1. Recursive time O(2^n) upper bound, stack O(n). Iterative time O(n), space O(1).

# Complexities above are per term; printing n terms using repeated iterative calls takes O(n^2).
