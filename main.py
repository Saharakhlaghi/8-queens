def print_board(board):
    for x in board:
        line = ""
        for col in range(len(board)):
            if col == x:
                line += "Q "
            else:
                line += "* "
        print(line)
    print()


def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve_n_queens(board, row, solution_count):
    if row == len(board):
        solution_count[0] += 1
        print(f"Case {solution_count[0]}:")
        print_board(board)
        return

    for col in range(len(board)):
        if is_safe(board, row, col):
            board[row] = col
            solve_n_queens(board, row + 1, solution_count)
            board[row] = -1


n = 8
board = [-1] * n
solution_count = [0]

solve_n_queens(board, 0, solution_count)

print(f"Total solutions: {solution_count[0]}")

n = 8
board = [-1] * n
solution_count = [0]
solve_n_queens(board, 0, solution_count)

