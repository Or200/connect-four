
def create_board(cols: int = 7, rows: int = 6) -> list[list[str]]:
    board_4 = []
    for height in range(rows):
        sub_board = []
        for wedit in range(cols):
            sub_board.append(" ")
        board_4.append(sub_board)
    return board_4


def column_is_full(board: list[list[str]], col: int) -> bool:
    count = 0
    for i in board:
        if i[col] == " ":
            count += 1
    return count == 0
        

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


def drop_disc(board: list[list[str]], col: int, mark: str) -> tuple[int,int] | None:
    row = -1
    if not column_is_full(board, col - 1):
        row = 5
        while board[row][col - 1] != " ":
            row -= 1
    else:    
        print("col full")
    return row, col - 1


def legal_moves(board: list[list[str]]) -> list[int]:
    legal = []
    for idx, cel in enumerate(board[0]):
        if cel == " ":
            legal.append(idx)
    return legal





