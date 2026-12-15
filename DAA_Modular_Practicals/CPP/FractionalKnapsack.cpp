#include <bits/stdc++.h>
using namespace std;

double knapsack(vector<pair<int,int>> items, int capacity) {
    // Sort by value/weight ratio
    sort(items.begin(),items.end(),[](auto a,auto b){
        return double(a.second)/a.first > double(b.second)/b.first;
    });
    double profit=0;
    for(auto item:items){
        int take=min(capacity,item.first); // Full or partial item
        profit+=double(take)*item.second/item.first;
        capacity-=take;
    }
    return profit;
}

int main() {
    vector<pair<int,int>> items={{10,60},{20,100},{30,120}};
    cout << "Maximum profit: " << knapsack(items,50);
}

// THEORY
// Fractional knapsack: sort by value/weight, take highest ratio first. Fractions allowed. Time O(n log n), auxiliary space depends on sorting implementation. Example profit 240.
