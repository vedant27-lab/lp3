#include <bits/stdc++.h>
using namespace std;

int fib(int n) {
    if(n <= 1) return n; // Base case
    return fib(n-1)+fib(n-2);
}
int iterative(int n) {
    int a=0, b=1;
    for(int i=0; i<n; i++) {
        int next=a+b;
        a=b;
        b=next;
    }
    return a;
}
int main() {
    int n=10;
    cout << "Recursive: " << fib(n) << endl;
    cout << "Iterative: " << iterative(n) << endl;
}

// THEORY
// Fibonacci: each term is the sum of the previous two. Base cases F(0)=0, F(1)=1. Recursive time O(2^n) upper bound, stack O(n). Iterative time O(n), space O(1).
