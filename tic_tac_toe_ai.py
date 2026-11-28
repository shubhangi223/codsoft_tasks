"""
CodSoft AI Internship - Task 2: Tic-Tac-Toe AI
A human plays X and the AI plays O. The AI uses Minimax to choose
an optimal move.
"""

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    """Display the 3x3 board."""
    print()
    for row in range(3):
        print(" " + " | ".join(board[row * 3:(row + 1) * 3]))
        if row < 2:
            print("---+---+---")
    print()


def get_winner(board):
    """Return X, O, or None if there is no winner yet."""
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    """A draw happens when all cells are filled and nobody won."""
    return get_winner(board) is None and EMPTY not in board


def minimax(board, is_ai_turn):
    """
    Explore possible moves recursively.
    AI tries to maximize the score; the human is assumed to minimize it.
    """
    winner = get_winner(board)

    if winner == AI:
        return 1
    if winner == HUMAN:
        return -1
    if is_draw(board):
        return 0

    if is_ai_turn:
        best_score = -float("inf")
        for index in range(9):
            if board[index] == EMPTY:
                board[index] = AI
                score = minimax(board, False)
                board[index] = EMPTY
                best_score = max(best_score, score)
        return best_score

    best_score = float("inf")
    for index in range(9):
        if board[index] == EMPTY:
            board[index] = HUMAN
            score = minimax(board, True)
            board[index] = EMPTY
            best_score = min(best_score, score)
    return best_score


def best_ai_move(board):
    """Return the index of the best available move for the AI."""
    best_score = -float("inf")
    move = None

    for index in range(9):
        if board[index] == EMPTY:
            board[index] = AI
            score = minimax(board, False)
            board[index] = EMPTY

            if score > best_score:
                best_score = score
                move = index

    return move


def play_game():
    """Run a game in the terminal."""
    board = [EMPTY] * 9
    print("Welcome to Tic-Tac-Toe AI!")
    print("You are X. The AI is O.")
    print("Choose a position from 1 to 9:")

    while True:
        print_board([str(i + 1) if cell == EMPTY else cell
                     for i, cell in enumerate(board)])

        try:
            position = int(input("Your move (1-9): ")) - 1
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if position < 0 or position > 8 or board[position] != EMPTY:
            print("That position is unavailable. Try again.")
            continue

        board[position] = HUMAN

        if get_winner(board) == HUMAN:
            print_board(board)
            print("You win!")
            break
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        ai_move = best_ai_move(board)
        board[ai_move] = AI
        print(f"AI chooses position {ai_move + 1}.")

        if get_winner(board) == AI:
            print_board(board)
            print("AI wins!")
            break
        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break


if __name__ == "__main__":
    play_game()
