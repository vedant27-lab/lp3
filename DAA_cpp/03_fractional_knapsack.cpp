#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
struct Item { int weight, profit; };
bool compare(Item a, Item b) {
    return (double)a.profit/a.weight > (double)b.profit/b.weight;
}
double knapsack(vector<Item>& items, int capacity) {
    sort(items.begin(), items.end(), compare);
    double profit = 0;
    for (Item item : items) {
        if (capacity == 0) break;
        int taken = min(capacity, item.weight);
        double fraction = (double)taken/item.weight;
        profit += fraction * item.profit;
        capacity -= taken;
        cout << "Weight " << item.weight << ", fraction: " << fraction << endl;
    }
    return profit;
}
int main() {
    vector<Item> items = {{10,60},{20,100},{30,120}};
    double result = knapsack(items, 50);
    cout << "Maximum profit: " << result << endl;
}
// O(n log n) time; typical std::sort O(log n) stack space.
