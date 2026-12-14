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
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2]:
            if board[row][0] != EMPTY:
                return board[row][0]

    # Check vertical wins
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] != EMPTY:
                return board[0][col]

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


# ============================================================
# 8. GAME TERMINATION
# ============================================================

def terminal(board):

    # Check if there is a winner or the board is full
    if winner(board) is not None or len(actions(board)) == 0:
        return True
    else:
        return False


# ============================================================
# 9. UTILITY
# ============================================================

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


# ============================================================
# 10. MAXIMISING PLAYER
# ============================================================

def max_value(board):

    # Stop if the game has ended
    if terminal(board):
        return utility(board)

    # Initialise the lowest possible score
    best_score = float("-inf")

    # Explore every available action
    for action in actions(board):

        # Simulate X's movement
        new_board = result(board, action)

        # Evaluate O's response
        score = min_value(new_board)

        # Keep the highest score
        if score > best_score:
            best_score = score

    return best_score


# ============================================================
# 11. MINIMISING PLAYER
# ============================================================

def min_value(board):

    # Stop if the game has ended
    if terminal(board):
        return utility(board)

    # Initialise the highest possible score
    best_score = float("inf")

    # Explore every available action
    for action in actions(board):

        # Simulate O's movement
        new_board = result(board, action)

        # Evaluate X's response
        score = max_value(new_board)

        # Keep the lowest score
        if score < best_score:
            best_score = score

    return best_score


# ============================================================
# 12. MINIMAX
# ============================================================

def minimax(board):

    # Check if the game has ended
    if terminal(board):
        return None

    # Identify the current player
    current_player = player(board)

    best_action = None

    # X wants the highest score
    if current_player == X:

        best_score = float("-inf")

        for action in actions(board):

            new_board = result(board, action)
            score = min_value(new_board)

            if score > best_score:
                best_score = score
                best_action = action

    # O wants the lowest score
    else:

        best_score = float("inf")

        for action in actions(board):

            new_board = result(board, action)
            score = max_value(new_board)

            if score < best_score:
                best_score = score
                best_action = action

    return best_action


# ============================================================
# 13. PLAY GAME
# ============================================================

def play_game():

    board = initial_state()

    human = X
    computer = O

    print("TIC-TAC-TOE WITH MINIMAX")
    print("------------------------------")
    print("You are X")
    print("Computer is O")
    print("Use coordinates between 0 and 2.")

    # Continue until the game ends
    while not terminal(board):

        print()
        print_board(board)
        print()

        current_player = player(board)

        # Human movement
        if current_player == human:

            try:
                row = int(input("Enter row (0-2): "))
                col = int(input("Enter column (0-2): "))

                action = (row, col)

                if action not in actions(board):
                    print("Invalid movement. Try again.")
                    continue

            except ValueError:
                print("Please enter a valid number.")
                continue

        # Computer movement
        elif current_player == computer:

            print("Computer is thinking...")

            action = minimax(board)

            print("Computer selected:", action)

        # Update the board
        board = result(board, action)

    # Display the final board
    print("\nFINAL BOARD")
    print("------------------------------")

    print_board(board)

    # Display the game outcome
    winning_player = winner(board)

    if winning_player == human:
        print("\nYou win!")

    elif winning_player == computer:
        print("\nComputer wins!")

    else:
        print("\nIt's a draw!")


# ============================================================
# 14. OPTIMISATION
# ============================================================

# Future improvement: Implement alpha-beta pruning


# ============================================================
# 15. GRAPHICAL INTERFACE
# ============================================================

# Future improvement: Create a graphical interface using Tkinter


# ============================================================
# 16. PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":
    play_game()