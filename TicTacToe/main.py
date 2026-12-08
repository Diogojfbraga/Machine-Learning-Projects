X = "X"
O = "O"
EMPTY = None



def initial_state():
    board = []
    for row in range(3):
        board.append([])
        for col in range(3):
            board[row].append(EMPTY)
    return board


board = initial_state()

def print_board(board):
    for rows in board:
        for cell in rows:
            if cell == EMPTY:
                cell = "-"
            print(cell, end=" ")

        print()

board[0][0] = X
board[1][1] = O

print_board(board)


