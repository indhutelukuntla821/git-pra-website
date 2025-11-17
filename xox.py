# Tic Tac Toe (XOX) Game - Two Player

# Function to display the board
def display_board(board):
    print()
    for i in range(3):
        print(f" {board[3*i]} | {board[3*i+1]} | {board[3*i+2]} ")
        if i < 2:
            print("-----------")
    print()

# Function to check if a move is valid
def is_valid_move(board, pos):
    return 0 <= pos < 9 and board[pos] == " "

# Function to check for a winner
def check_winner(board):
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    for a, b, c in win_positions:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None

# Function to check if the board is full (tie)
def is_board_full(board):
    return " " not in board

# Main game logic
def play_game():
    board = [" "] * 9
    current_player = "X"
    print("Welcome to XOX (Tic Tac Toe) Game!")
    print("Positions are numbered 1 to 9 like this:")
    print(" 1 | 2 | 3 \n-----------\n 4 | 5 | 6 \n-----------\n 7 | 8 | 9 ")

    while True:
        display_board(board)
        try:
            move = int(input(f"Player {current_player}, enter your move (1-9): ")) - 1
        except ValueError:
            print("❌ Invalid input! Please enter a number between 1 and 9.")
            continue

        if not is_valid_move(board, move):
            print("⚠️ Invalid move! That spot is already taken or out of range.")
            continue

        board[move] = current_player

        # Check for winner
        winner = check_winner(board)
        if winner:
            display_board(board)
            print(f"🎉 Player {winner} wins!")
            break

        # Check for tie
        if is_board_full(board):
            display_board(board)
            print("🤝 It's a draw!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"

# Run the game
if __name__ == "__main__":
    play_game()


