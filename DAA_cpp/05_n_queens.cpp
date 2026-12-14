#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
bool safe(const vector<int>& board, int row, int col) {
    for (int r = 0; r < (int)board.size(); r++) {
        int c = board[r];
        if (c != -1 && (c == col || abs(r-row) == abs(c-col))) return false;
    }
    return true;
}
bool solve(vector<int>& board, int row, int fixedRow) {
    int n = board.size();
    if (row == n) return true;
    if (row == fixedRow) return solve(board, row+1, fixedRow);
    for (int col = 0; col < n; col++) {
        if (safe(board, row, col)) {
            board[row] = col;
            if (solve(board, row+1, fixedRow)) return true;
            board[row] = -1;
        }
    }
    return false;
}
int main() {
    int n, r, c;
    cout << "Board size: "; cin >> n;
    cout << "Fixed queen row and column (0-based): "; cin >> r >> c;
    if (!cin || n <= 0 || r < 0 || r >= n || c < 0 || c >= n) return 1;
    vector<int> board(n, -1);
    board[r] = c;
    if (solve(board, 0, r)) {
        for (int col : board) {
            for (int j = 0; j < n; j++) cout << (j == col ? 1 : 0) << " ";
            cout << endl;
        }
    } else cout << "No solution" << endl;
}
// O(n^2 * n!) loose time upper bound, O(n) auxiliary space.
