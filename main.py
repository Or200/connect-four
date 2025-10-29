from c4.board import create_board, render, drop_disc, legal_moves

if __name__ == "__main__":
    my_board = create_board()
    my_board[5][2] = "X"
    my_board[4][2] = "X"
    my_board[3][2] = "X"
    my_board[2][2] = "X"
    my_board[1][2] = "X"
    my_board[0][2] = "X"
    print(render(my_board))
    # print(drop_disc(my_board, 3, "x"))
    print(legal_moves(my_board))

    