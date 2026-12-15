def knapsack(w, v, W):
    n = len(w)
    dp = [[0]*(W+1) for i in range(n+1)]
    for i in range(1, n+1):
        for c in range(W+1):
            dp[i][c] = dp[i-1][c]  # Skip item
            if w[i-1] <= c:
                take = v[i-1] + dp[i-1][c-w[i-1]]
                dp[i][c] = max(dp[i][c], take)
    return dp[n][W]


def main():
    w = [10, 20, 30]
    v = [60, 100, 120]
    print("Maximum profit:", knapsack(w, v, 50))

main()

# THEORY
# 0/1 knapsack: each item is taken once or skipped. DP stores best profit for first i items and capacity c. Time O(nW), space O(nW). Example profit 220.
