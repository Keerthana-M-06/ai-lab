import math

def actions(state):
    """RETURNS all empty cells (indices 0-8) in the 3x3 board."""
    return [i for i, cell in enumerate(state) if cell == ' ']

def result(state, action):
    """
    RETURNS a new board state.
    - Even number of marks -> Player 1's turn (MAX -> 'X')
    - Odd number of marks  -> Player 2's turn (MIN -> 'O')
    """
    new_state = state.copy()
    if state.count('X') == state.count('O'):
        new_state[action] = 'X'  # Player 1 (MAX)
    else:
        new_state[action] = 'O'  # Player 2 (MIN)
    return new_state

def check_winner(state):
    """Helper to check if X or O has 3 marks in a row, column, or diagonal."""
    win_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    for a, b, c in win_combinations:
        if state[a] == state[b] == state[c] and state[a] != ' ':
            return state[a]
    return None

def terminal_test(state):
    """RETURNS True if Player 1 wins, Player 2 wins, or board is full."""
    if check_winner(state) is not None:
        return True
    if ' ' not in state:
        return True
    return False

def utility(state):
    """RETURNS +1 if Player 1 (X) wins, -1 if Player 2 (O) wins, 0 for draw."""
    winner = check_winner(state)
    if winner == 'X':
        return 1
    elif winner == 'O':
        return -1
    else:
        return 0

def max_value(state):
    """RETURNS a utility value for Player 1 (MAX - X)."""
    if terminal_test(state):
        return utility(state)
    
    v = -math.inf
    for a in actions(state):
        v = max(v, min_value(result(state, a)))
    return v

def min_value(state):
    """RETURNS a utility value for Player 2 (MIN - O)."""
    if terminal_test(state):
        return utility(state)
    
    v = math.inf
    for a in actions(state):
        v = min(v, max_value(result(state, a)))
    return v

def minimax_decision(state):
    """RETURNS argmax over a in ACTIONS(state) MIN-VALUE(RESULT(state, a))."""
    best_action = None
    best_val = -math.inf
    
    for a in actions(state):
        val = min_value(result(state, a))
        if val > best_val:
            best_val = val
            best_action = a
            
    return best_action

def print_board(state):
    """Displays the 3x3 board."""
    print()
    for i in range(0, 9, 3):
        print(f" {state[i]} | {state[i+1]} | {state[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()

def get_user_move(state, player_label):
    """Takes and validates user input for the current player."""
    while True:
        try:
            move = int(input(f"{player_label}, enter your move (0-8): "))
            if move in actions(state):
                return move
            print("Invalid move! Position is either occupied or out of range (0-8).")
        except ValueError:
            print("Invalid input! Please enter a number from 0 to 8.")

# --- Main Game Loop ---
def play_game():
    state = [' ' for _ in range(9)]
    
    print("=== TIC-TAC-TOE: PLAYER 1 vs PLAYER 2 ===")
    print("Player 1 = 'X' (MAX) | Player 2 = 'O' (MIN)")
    print("Board positions (0-8):")
    print(" 0 | 1 | 2 \n---+---+---\n 3 | 4 | 5 \n---+---+---\n 6 | 7 | 8 \n")

    turn = 1

    # Step 1: Take user inputs until terminal state is reached
    while not terminal_test(state):
        print_board(state)
        if turn == 1:
            move = get_user_move(state, "Player 1 (X)")
            state = result(state, move)
            turn = 2
        else:
            move = get_user_move(state, "Player 2 (O)")
            state = result(state, move)
            turn = 1

    # Step 2: Show final board and Utility Value result at the end
    print_board(state)
    final_util = utility(state)

    print("=" * 40)
    if final_util == 1:
        print("Result: Player 1 (X) Wins!")
    elif final_util == -1:
        print("Result: Player 2 (O) Wins!")
    else:
        print("Result: It's a Draw!")
    print(f"Utility Value: {final_util:+d}")
    print("=" * 40)

if __name__ == "__main__":
    play_game()
