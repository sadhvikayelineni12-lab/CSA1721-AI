def solve(board, row):
    if row == 8:
        for r in board:
            print(" ".join("Q" if x == 1 else "." for x in r))
        return True

    for col in range(8):
        if all(board[i][col] == 0 for i in range(row)) and \
           all(board[i][j] == 0 for i, j in
               [(row-k-1, col-k-1) for k in range(row)
                if col-k-1 >= 0]) and \
           all(board[i][j] == 0 for i, j in
               [(row-k-1, col+k+1) for k in range(row)
                if col+k+1 < 8]):
            board[row][col] = 1
            if solve(board, row+1):
                return True
            board[row][col] = 0
    return False

board = [[0]*8 for _ in range(8)]
solve(board, 0)