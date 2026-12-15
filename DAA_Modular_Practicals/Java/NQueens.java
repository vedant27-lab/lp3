import java.util.*;
public class NQueens {
static int n=4;
static int[] board={1,-1,-1,-1}; // First queen fixed
static boolean isSafe(int row, int c) {
    boolean safe=true;
    for(int r=0;r<row;r++) // Check column and diagonal
        if(board[r]==c || Math.abs(board[r]-c)==row-r) safe=false;
    return safe;
}

static boolean solve(int row){
    if(row==n){
        for(int r=0;r<n;r++){
            for(int c=0;c<n;c++) System.out.print((board[r]==c?"Q":".")+" ");
            System.out.println();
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
public static void main(String[] args){ if(!solve(1)) System.out.println("No solution"); }
}


// THEORY
// N-Queens: place one queen per row, reject same column or diagonal, backtrack on failure. First queen fixed at zero-based (0,1). Search has O(n!) candidate placements; scanning columns and safety checks gives a conservative O(n^2 * n!) time bound. Auxiliary space O(n).
