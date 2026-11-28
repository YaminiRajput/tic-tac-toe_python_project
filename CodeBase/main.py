WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6)              # diagonals
]


def show_board(board):
    cells = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    print()
    print(f" {cells[0]} | {cells[1]} | {cells[2]} ")
    print("---+---+---")
    print(f" {cells[3]} | {cells[4]} | {cells[5]} ")
    print("---+---+---")
    print(f" {cells[6]} | {cells[7]} | {cells[8]} ")
    print()


def get_winning_line(board):
    for line in WINNING_LINES:
        a, b, c = line
        if board[a] != " " and board[a] == board[b] == board[c]:
            return line
    return None


def play_game():
    board = [" "] * 9
    player = "X"

    while True:
        show_board(board)
        choice = input(f"Player {player}, choose a position (1-9): ").strip()

        try:
            position = int(choice)
        except ValueError:
            print("Invalid position. Enter a number from 1 to 9.")
            continue

        if position < 1 or position > 9:
            print("Invalid position. Enter a number from 1 to 9.")
            continue

        index = position - 1
        if board[index] != " ":
            print(f"Position {position} is already taken. Choose another position.")
            continue

        board[index] = player
        show_board(board)

        winning_line = get_winning_line(board)
        if winning_line:
            positions = "-".join(str(i + 1) for i in winning_line)
            print(f"Player {player} wins!")
            print(f"Winning line: {positions}")
            return

        if " " not in board:
            print("Board is full after 9 moves")
            print("It's a draw! No moves left.")
            return

        player = "O" if player == "X" else "X"


def main():
    while True:
        play_game()
        while True:
            again = input("Play again? (y/n): ").strip().lower()
            if again == "y":
                break
            if again == "n":
                print("Thanks for playing!")
                return
            print("Please enter y or n.")


if __name__ == "__main__":
    main()
