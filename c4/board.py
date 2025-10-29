def board(y: int = 6, x: int = 7):
    board_4 = []
    for height in range(y):
        sub_board = []
        for wedit in range(x):
            sub_board.append(" ")
        board_4.append(sub_board)
    return board_4

def render(board: list[list[str]], one_based_cols: bool = True) -> str:
    my_str = ''
    my_str += ("=" * len(board[0]) * 5)
    my_str += "\n"
    my_str += "  "
    for i in range(len(board[0])):
        my_str += f"{i + 1}.   "
    my_str += "\n"
    for i, v in enumerate(board):
        my_str += f"{v} \n"
    my_str += ("=" * len(board[0]) * 5)
    
    return my_str