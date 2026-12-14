#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int knapsack(const vector<int>& weights, const vector<int>& values, int W) {
    int n = weights.size();
    vector<vector<int>> dp(n+1, vector<int>(W+1, 0));
    for (int i = 1; i <= n; i++) {
        for (int w = 0; w <= W; w++) {
            dp[i][w] = dp[i-1][w];
            if (weights[i-1] <= w) {
                dp[i][w] = max(dp[i][w], values[i-1] + dp[i-1][w-weights[i-1]]);
            }
        }
    }
    return dp[n][W];
}
int main() {
    vector<int> weights = {10,20,30}, values = {60,100,120};
    cout << "Maximum profit: " << knapsack(weights, values, 50) << endl;
}
// O(nW) time and space.
