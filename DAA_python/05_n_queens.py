def safe(board, row, col):
    for r, c in enumerate(board):
        if c != -1 and (c == col or abs(r-row) == abs(c-col)):
            return False
    return True


def solve(board, row, fixed_row):
    n = len(board)
    if row == n:
        return True
    if row == fixed_row:
        return solve(board, row+1, fixed_row)
    for col in range(n):
        if safe(board, row, col):
            board[row] = col
            if solve(board, row+1, fixed_row):
                return True
            board[row] = -1  # Backtrack
    return False

n = int(input("Board size: "))
r, c = map(int, input("Fixed queen row and column (0-based): ").split())
if n <= 0 or not (0 <= r < n and 0 <= c < n):
    print("Invalid position")
else:
    board = [-1] * n
    board[r] = c
    if solve(board, 0, r):
        for col in board:
            print(*(1 if j == col else 0 for j in range(n)))
    else:
        print("No solution")
# O(n^2 * n!) loose time upper bound, O(n) auxiliary space.
