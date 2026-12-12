import copy

X = "X"
O = "O"
EMPTY = None


# ============================================================
# 1. INITIAL BOARD
# ============================================================

def initial_state():
    board = []

    for row in range(3):
        board.append([])

        for col in range(3):
            board[row].append(EMPTY)

    return board


# ============================================================
# 2. DISPLAY BOARD
# ============================================================

def print_board(board):

    for row in board:
        for cell in row:

            if cell == EMPTY:
                cell = "-"

            print(cell, end=" ")

        print()


# ============================================================
# 3. CURRENT PLAYER
# ============================================================

def player(board):
    x_count = 0
    o_count = 0

    for row in board:
        for cell in row:

            if cell == X:
                x_count += 1

            if cell == O:
                o_count += 1

    return X if x_count == o_count else O


# ============================================================
# 4. AVAILABLE ACTIONS
# ============================================================

def actions(board):
    available_actions = set()

    for index_row, row in enumerate(board):
        for index_cell, cell in enumerate(row):

            if cell == EMPTY:
                position = (index_row, index_cell)
                available_actions.add(position)

    return available_actions


# ============================================================
# 5. COPY BOARD
# ============================================================

def copy_board(board):
    new_board = copy.deepcopy(board)

    return new_board


# ============================================================
# 6. STATE TRANSITION
# ============================================================

def result(board, action):

    # Validate the action
    valid_actions = actions(board)

    if action not in valid_actions:
        raise ValueError("Invalid action")

    # Identify the player and copy the board
    current_player = player(board)
    new_board = copy_board(board)

    # Place the symbol on the copied board
    row, col = action
    new_board[row][col] = current_player

    return new_board


# ============================================================
# 7. WINNER
# ============================================================

def winner(board):

    # Check horizontal wins
    for  row in range(3):
        if board[row][0] == board[row][1] == board[row][2]:
            if board[row][0] != EMPTY:
                return board[row][0]

    # Check vertical wins
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] != EMPTY:
                return board[0][col]

    # Check diagonal wins
    # Check main diagonal
    if board[0][0] == board[1][1] == board[2][2]:
        if board[1][1] != EMPTY:
            return board[1][1]

    # Check opposite diagonal
    if board[0][2] == board[1][1] == board[2][0]:
        if board[1][1] != EMPTY:
            return board[1][1]

    # No winner found
    return None
    # Return X, O or None
    pass


# ============================================================
# 8. GAME TERMINATION
# ============================================================

def terminal(board):

    # Check if there is a winner
    if winner(board) != None or len(actions(board)) == 0:
        return True
    else:
        return False
    pass

# ============================================================
# 9. UTILITY
# ============================================================
test_board = [
    [X, X, X],
    [O, EMPTY, O],
    [EMPTY, EMPTY, EMPTY]
]


def utility(board):

    # Identify the winning player
    winning_player = winner(board)

    # Return 1 if X wins
    if winning_player == X:
        return 1

    # Return -1 if O wins
    elif winning_player == O:
        return -1

    # Return 0 for a draw
    else:
        return 0


print_board(test_board)
print("Utility:", utility(test_board))

# ============================================================
# 10. MAXIMISING PLAYER
# ============================================================

def max_value(board):

    # TODO: Check if the game has ended
    # TODO: Explore possible actions recursively
    # TODO: Return the highest score

    pass


# ============================================================
# 11. MINIMISING PLAYER
# ============================================================

def min_value(board):

    # TODO: Check if the game has ended
    # TODO: Explore possible actions recursively
    # TODO: Return the lowest score

    pass


# ============================================================
# 12. MINIMAX
# ============================================================

def minimax(board):

    # TODO: Check if the game has ended
    # TODO: Determine the current player
    # TODO: Evaluate available actions
    # TODO: Return the best action

    pass


# ============================================================
# 13. PLAY GAME
# ============================================================

def play_game():

    # TODO: Initialise the board
    # TODO: Handle human movements
    # TODO: Handle AI movements
    # TODO: Repeat until the game ends
    # TODO: Display the result

    pass


# ============================================================
# 14. OPTIMISATION
# ============================================================

# TODO: Implement alpha-beta pruning
# TODO: Compare algorithm performance


# ============================================================
# 15. GRAPHICAL INTERFACE
# ============================================================

# TODO: Create a graphical interface using Tkinter


# ============================================================
# 16. TESTING
# ============================================================

# board = initial_state()

# board[0][0] = X
# board[1][1] = O

# print("Original board:")
# print_board(board)

# print("\nCurrent player:", player(board))
# print("Available actions:", actions(board))

# new_board = result(board, (0, 1))

# print("\nNew board:")
# print_board(new_board)

# print("\nNext player:", player(new_board))