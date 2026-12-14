#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <chrono>
#include <numeric>
using namespace std;
mt19937 rng(42);
int partition(vector<int>& a, int low, int high, bool randomized) {
    if (randomized) {
        uniform_int_distribution<int> dist(low, high);
        swap(a[dist(rng)], a[high]);
    }
    int pivot = a[high], i = low-1;
    for (int j = low; j < high; j++) {
        if (a[j] <= pivot) swap(a[++i], a[j]);
    }
    swap(a[i+1], a[high]);
    return i+1;
}
void quickSort(vector<int>& a, int low, int high, bool randomized) {
    if (low < high) {
        int p = partition(a, low, high, randomized);
        quickSort(a, low, p-1, randomized);
        quickSort(a, p+1, high, randomized);
    }
}
void test(const vector<int>& data, const string& label) {
    for (bool randomized : {false, true}) {
        vector<int> a = data;
        auto start = chrono::steady_clock::now();
        quickSort(a, 0, (int)a.size()-1, randomized);
        auto end = chrono::steady_clock::now();
        cout << label << " " << (randomized ? "Randomized" : "Deterministic")
             << ": " << chrono::duration<double, milli>(end-start).count()
             << " ms; sorted=" << is_sorted(a.begin(), a.end()) << endl;
    }
}
int main() {
    vector<int> data(500);
    iota(data.begin(), data.end(), 0);
    test(data, "Sorted");
    reverse(data.begin(), data.end());
    test(data, "Reverse");
    shuffle(data.begin(), data.end(), rng);
    test(data, "Random");
}
// Best/average O(n log n), worst O(n^2); randomized expected O(n log n) for distinct keys.
// Stack O(log n) balanced/expected, O(n) worst.
