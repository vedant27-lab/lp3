18 standalone programs. Sample inputs are hardcoded for easy revision; edit values to try other inputs. N-Queens prints first solution.
Python: python Fibonacci.py
C++: g++ -std=c++17 Fibonacci.cpp -o fib
Java: javac Fibonacci.java then java Fibonacci

Fibonacci: each term is the sum of the previous two. Base cases F(0)=0, F(1)=1. Recursive time O(2^n) upper bound, stack O(n). Iterative time O(n), space O(1).

Huffman: greedy lossless prefix coding. Merge the two lowest frequencies repeatedly. Left edge 0, right edge 1. Tree construction O(n log n), space O(n); printing/storing codes adds total code length (Python also copies codes during merges).

Fractional knapsack: sort by value/weight, take highest ratio first. Fractions allowed. Time O(n log n), auxiliary space depends on sorting implementation. Example profit 240.

0/1 knapsack: each item is taken once or skipped. DP stores best profit for first i items and capacity c. Time O(nW), space O(nW). Example profit 220.

N-Queens: place one queen per row, reject same column or diagonal, backtrack on failure. First queen fixed at zero-based (0,1). Search has O(n!) candidate placements; scanning columns and safety checks gives a conservative O(n^2 * n!) time bound. Auxiliary space O(n).

Quicksort: partition around pivot, then recursively sort both sides. Deterministic uses last element; randomized selects random pivot. Average/expected O(n log n), worst O(n^2). Stack average O(log n), worst O(n).