import java.util.*;
public class ZeroOneKnapsack {
static int knapsack(int[] w, int[] v, int W) {
    int n = w.length;
    int[][] dp=new int[n+1][W+1];
    for(int i=1;i<=n;i++){
        for(int c=0;c<=W;c++){
            dp[i][c]=dp[i-1][c]; // Skip item
            if(w[i-1]<=c) // Take item if better
                dp[i][c]=Math.max(dp[i][c],v[i-1]+dp[i-1][c-w[i-1]]);
        }
    }
    return dp[n][W];
}

public static void main(String[] args) {
    int[] w={10,20,30}, v={60,100,120};
    System.out.println("Maximum profit: "+knapsack(w,v,50));
}
}

// THEORY
// 0/1 knapsack: each item is taken once or skipped. DP stores best profit for first i items and capacity c. Time O(nW), space O(nW). Example profit 220.
