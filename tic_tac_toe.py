import math
import random

# Initialize the board layout with numbers 1-9
board = [str(i) for i in range(1, 10)]
HUMAN = "X"
AI = "O"

def print_board():
    """Renders the game board in the console."""
    print("\n")
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} ")
        if i < 2:
            print("---+---+---")
    print("\n")

def is_winner(b, player):
    """Checks if the specified player has won the match."""
    win_states = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    return any(all(b[cell] == player for cell in state) for state in win_states)

def get_empty_cells(b):
    """Returns a list of indexes that are still available."""
    return [i for i, cell in enumerate(b) if cell not in ["X", "O"]]

def minimax(state, depth, is_maximizing):
    """Evaluates all possible future boards to find the best move."""
    avail_spots = get_empty_cells(state)

    if is_winner(state, AI):
        return 10 - depth
    if is_winner(state, HUMAN):
        return depth - 10
    if not avail_spots:
        return 0

    if is_maximizing:
        best_score = -math.inf
        for spot in avail_spots:
            state[spot] = AI
            score = minimax(state, depth + 1, False)
            state[spot] = str(spot + 1)
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for spot in avail_spots:
            state[spot] = HUMAN
            score = minimax(state, depth + 1, True)
            state[spot] = str(spot + 1)
            best_score = min(score, best_score)
        return best_score

def get_ai_move():
    """Determines the optimal placement choice for the AI."""
    best_score = -math.inf
    best_move = None
    avail_spots = get_empty_cells(board)
    
    # If starting first or early game, pick a random corner/center for optimization
    if len(avail_spots) == 9:
        return random.choice([0, 2, 4, 6, 8])

    for spot in avail_spots:
        board[spot] = AI
        score = minimax(board, 0, False)
        board[spot] = str(spot + 1)
        if score > best_score:
            best_score = score
            best_move = spot
    return best_move

def play_game():
    """Main game engine execution loop."""
    print("--- Welcome to Tic-Tac-Toe vs Unbeatable AI ---")
    print_board()

    while get_empty_cells(board):
        # Human Move Sequence
        try:
            move = int(input("Choose a cell position (1-9): ")) - 1
            if move not in get_empty_cells(board):
                print("Invalid move! That spot is already occupied.")
                continue
        except ValueError:
            print("Please input a valid number from 1 to 9.")
            continue

        board[move] = HUMAN
        print_board()

        if is_winner(board, HUMAN):
            print("Incredible! You beat the AI!")
            break

        if not get_empty_cells(board):
            print("It's a draw!")
            break

        # AI Move Sequence
        print("AI is calculating its turn...")
        ai_spot = get_ai_move()
        board[ai_spot] = AI
        print_board()

        if is_winner(board, AI):
            print("AI wins! Better luck next time.")
            break
    else:
        print("It's a draw!")

if __name__ == "__main__":
    play_game()
