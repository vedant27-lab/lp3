import java.util.*;
public class FractionalKnapsack {
static double knapsack(int[][] items, int capacity) {
    // Sort by value/weight ratio
    Arrays.sort(items,(a,b)->Double.compare((double)b[1]/b[0],(double)a[1]/a[0]));
    double profit=0;
    for(int[] item:items){
        int take=Math.min(capacity,item[0]); // Full or partial item
        profit+=(double)take*item[1]/item[0]; capacity-=take;
    }
    return profit;
}

public static void main(String[] args) {
    int[][] items={{10,60},{20,100},{30,120}};
    System.out.println("Maximum profit: "+knapsack(items,50));
}
}

// THEORY
// Fractional knapsack: sort by value/weight, take highest ratio first. Fractions allowed. Time O(n log n), auxiliary space depends on sorting implementation. Example profit 240.
