def in_bounds(board: list[list[str]], row: int, col: int) -> bool:
    return len(board) >= row > 0 and len(board[0]) >= col > 0

def has_winner_from(board: list[list[str]], row: int, col: int) -> bool:
    pass

def check_f_b(board: list[list[str]], row: int, col: int) -> bool:
    count = 1
    col_f = col 
    col_b = col

    tag = board[row - 1][col - 1]
    while count != 4:
        if in_bounds(board, row, col_f):
            if board[row][col_f] == tag:
                count += 1
            


