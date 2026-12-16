from typing import List
from ai_player import AI, EMPTY, HUMAN, best_move, check_winner


def print_board(board: List[str]) -> None:
    """Display the 3x3 board with cell numbers for empty slots."""
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            idx = row * 3 + col
            cells.append(board[idx] if board[idx] != EMPTY else str(idx))
        print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
        if row < 2:
            print("---+---+---")
    print()


def play_game() -> None:
    board = [EMPTY] * 9
    print("Welcome to Tic-Tac-Toe! You are 'X', AI is 'O'.")

    while True:
        print_board(board)
        result = check_winner(board)
        if result is not None:
            if result == "DRAW":
                print("It's a draw!")
            else:
                print(f"Winner: {result}")
            break

        # Human turn
        while True:
            raw = input("Enter your move (0-8): ").strip()
            if raw.isdigit():
                pos = int(raw)
                if 0 <= pos <= 8 and board[pos] == EMPTY:
                    board[pos] = HUMAN
                    break
            print("Invalid move. Choose an empty number from 0 to 8.")

        if check_winner(board) is not None:
            print_board(board)
            res = check_winner(board)
            print("It's a draw!" if res == "DRAW" else f"Winner: {res}")
            break

        # AI turn
        ai_pos = best_move(board)
        if ai_pos != -1:
            board[ai_pos] = AI
            print(f"AI chose position {ai_pos}.")


if __name__ == "__main__":
    play_game()
