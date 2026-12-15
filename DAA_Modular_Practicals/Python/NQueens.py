def is_safe(board, row, col):
    for r in range(row):
        if board[r] == col or abs(board[r]-col) == row-r:
            return False
    return True


def solve(board, row):
    n = len(board)
    if row == n:
        return True
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            if solve(board, row+1):
                return True
            board[row] = -1  # Undo placement
    return False


def print_board(board):
    for col in board:
        print(" ".join("Q" if j == col else "." for j in range(len(board))))


def main():
    board = [1, -1, -1, -1]  # First queen fixed
    if solve(board, 1):
        print_board(board)
    else:
        print("No solution")

main()

# THEORY
# N-Queens: place one queen per row, reject same column or diagonal, backtrack on failure. First queen fixed at zero-based (0,1). Search has O(n!) candidate placements; scanning columns and safety checks gives a conservative O(n^2 * n!) time bound. Auxiliary space O(n).
