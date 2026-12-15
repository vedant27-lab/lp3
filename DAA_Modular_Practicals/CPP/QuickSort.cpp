#include <bits/stdc++.h>
using namespace std;

int partition(vector<int>& a, int low, int high) {
    int pivot=a[high],i=low;
    for(int j=low;j<high;j++) // Move smaller values left
        if(a[j]<=pivot) swap(a[i++],a[j]);
    swap(a[i],a[high]); // Place pivot
    return i;
}

void quicksort(vector<int>& a,int low,int high,bool randomized){
    if(low>=high) return;
    if(randomized) swap(a[low+rand()%(high-low+1)],a[high]);
    int i=partition(a,low,high);
    quicksort(a,low,i-1,randomized);
    quicksort(a,i+1,high,randomized);
}
int main(){
    vector<int> a={8,3,1,7,4},b=a;
    quicksort(a,0,a.size()-1,false);
    quicksort(b,0,b.size()-1,true);
    for(int x:a) cout<<x<<' '; cout<<endl;
    for(int x:b) cout<<x<<' ';
}


// THEORY
// Quicksort: partition around pivot, then recursively sort both sides. Deterministic uses last element; randomized selects random pivot. Average/expected O(n log n), worst O(n^2). Stack average O(log n), worst O(n).
