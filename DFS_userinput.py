# Define the dimensions of the puzzle
N = 3

# Structure to store a state of the puzzle
class PuzzleState:
    def __init__(self, board, x, y, depth):
        self.board = board
        self.x = x
        self.y = y
        self.depth = depth

# Possible moves: Left, Right, Up, Down
row = [0, 0, -1, 1]
col = [-1, 1, 0, 0]

# Function to check if a given state is the goal state
def is_goal_state(board, goal):
    return board == goal

# Function to check if a move is valid
def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N

# Function to print the board
def print_board(board):
    for r in board:
        print(' '.join(map(str, r)))
    print("--------")

# Helper function to get a 3x3 board from user input
def get_board_input(prompt_name):
    print(f"Enter the {prompt_name} (3 rows of 3 space-separated numbers, use 0 for blank):")
    board = []
    for i in range(N):
        while True:
            try:
                row_vals = list(map(int, input(f"Row {i + 1}: ").strip().split()))
                if len(row_vals) != N:
                    print(f"Please enter exactly {N} numbers.")
                    continue
                board.append(row_vals)
                break
            except ValueError:
                print("Invalid input. Please enter integers separated by spaces.")
    return board

# Helper function to automatically find the coordinates of the blank tile (0)
def find_blank_tile(board):
    for i in range(N):
        for j in range(N):
            if board[i][j] == 0:
                return i, j
    return -1, -1

# Depth-First Search to solve the 8-puzzle problem
def solve_puzzle_dfs(start, goal, x, y):
    stack = []
    visited = set()

    stack.append(PuzzleState(start, x, y, 0))
    visited.add(tuple(map(tuple, start)))

    while stack:
        curr = stack.pop()

        # Print the current board
        print(f'Depth: {curr.depth}')
        print_board(curr.board)

        # Check if goal state is reached
        if is_goal_state(curr.board, goal):
            print(f'Goal state reached at depth {curr.depth}')
            return

        # Explore possible moves
        for i in range(4):
            new_x = curr.x + row[i]
            new_y = curr.y + col[i]

            if is_valid(new_x, new_y):
                new_board = [r[:] for r in curr.board]
                # Swap the tiles
                new_board[curr.x][curr.y], new_board[new_x][new_y] = new_board[new_x][new_y], new_board[curr.x][curr.y]

                # If this state has not been visited before, push to stack
                board_tuple = tuple(map(tuple, new_board))
                if board_tuple not in visited:
                    visited.add(board_tuple)
                    stack.append(PuzzleState(new_board, new_x, new_y, curr.depth + 1))

    print('No solution found (DFS explored all reachable states)')

# Driver Code
if __name__ == '__main__':
    start = get_board_input("Initial State")
    goal = get_board_input("Goal State")
    
    x, y = find_blank_tile(start)
    
    if x == -1 or y == -1:
        print("Error: Initial state must contain a '0' representing the blank space.")
    else:
        print('\nInitial State:')
        print_board(start)
        solve_puzzle_dfs(start, goal, x, y)
