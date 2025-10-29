from c4.board import create_board, render, drop_disc, legal_moves
from c4.rules import check_f_b

if __name__ == "__main__":
    my_board = create_board()
    my_board[5][2] = "X"
    my_board[5][3] = "X"
    my_board[5][4] = "X"
    my_board[5][5] = "X"
    print(render(my_board))
    # print(drop_disc(my_board, 3, "x"))
    # print(legal_moves(my_board))
    check_f_b(my_board, 5, 2)
    