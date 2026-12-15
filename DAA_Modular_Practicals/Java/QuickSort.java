import java.util.*;
public class QuickSort {
static void swap(int[] a,int i,int j){ int t=a[i]; a[i]=a[j]; a[j]=t; }
static int partition(int[] a, int low, int high) {
    int pivot=a[high],i=low;
    for(int j=low;j<high;j++) // Move smaller values left
        if(a[j]<=pivot) swap(a,i++,j);
    swap(a,i,high); // Place pivot
    return i;
}

static void quicksort(int[] a,int low,int high,boolean randomized){
    if(low>=high) return;
    if(randomized) swap(a,low+new Random().nextInt(high-low+1),high);
    int i=partition(a,low,high);
    quicksort(a,low,i-1,randomized);
    quicksort(a,i+1,high,randomized);
}
public static void main(String[] args){
    int[] a={8,3,1,7,4},b=a.clone();
    quicksort(a,0,a.length-1,false);
    quicksort(b,0,b.length-1,true);
    System.out.println(Arrays.toString(a));
    System.out.println(Arrays.toString(b));
}
}


// THEORY
// Quicksort: partition around pivot, then recursively sort both sides. Deterministic uses last element; randomized selects random pivot. Average/expected O(n log n), worst O(n^2). Stack average O(log n), worst O(n).
