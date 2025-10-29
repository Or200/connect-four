def in_bounds(board: list[list[str]], row: int, col: int) -> bool:
    return len(board) >= row and len(board[0]) >= col

