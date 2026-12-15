#include <bits/stdc++.h>
using namespace std;

int n=4, board[4]={1,-1,-1,-1}; // First queen fixed
bool isSafe(int row, int c) {
    bool safe=true;
    for(int r=0;r<row;r++) // Check column and diagonal
        if(board[r]==c || abs(board[r]-c)==row-r) safe=false;
    return safe;
}

bool solve(int row){
    if(row==n){
        for(int r=0;r<n;r++){
            for(int c=0;c<n;c++) cout<<(board[r]==c?'Q':'.')<<' ';
            cout<<endl;
        }
        return true;
    }
    for(int c=0;c<n;c++){
        if(isSafe(row,c)){
            board[row]=c;
            if(solve(row+1)) return true;
            board[row]=-1; // Backtrack
        }
    }
    return false;
}
int main(){ if(!solve(1)) cout<<"No solution"; }


// THEORY
// N-Queens: place one queen per row, reject same column or diagonal, backtrack on failure. First queen fixed at zero-based (0,1). Search has O(n!) candidate placements; scanning columns and safety checks gives a conservative O(n^2 * n!) time bound. Auxiliary space O(n).
