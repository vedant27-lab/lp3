#include <iostream>
using namespace std;

int fiboIter(int n){
    int a = 0, b = 1, c;

    for(int i = 0; i<n; i++){
        c = a+b;
        a = b;
        b = c;
    }
    return a;
}

int fiboRec(int n){
    if(n<=1){
        return n;
    }
    return fiboRec(n-1) + fiboRec(n-2);
}


int main(){
    cout << fiboIter(6) <<endl;
    cout << fiboRec(10);
}