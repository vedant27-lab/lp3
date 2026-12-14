#include <iostream>
using namespace std;

void iterative(int n) {
    long long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        cout << a << " ";
        long long next = a + b;
        a = b;
        b = next;
    }
    cout << endl;
}
long long fib(int n) {
    if (n <= 1) return n;
    return fib(n-1) + fib(n-2);
}
int main() {
    int n;
    cout << "Number of terms (0-30): ";
    if (!(cin >> n) || n < 0 || n > 30) return 1;
    cout << "Iterative: ";
    iterative(n);
    cout << "Recursive: ";
    for (int i = 0; i < n; i++) cout << fib(i) << " ";
    cout << endl;
}
// Iterative O(n) time, O(1) space; recursive O(2^n) upper bound, O(n) stack.
