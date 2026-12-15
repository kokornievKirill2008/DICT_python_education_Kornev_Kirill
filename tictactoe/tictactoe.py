def print_board(board):
    print("---------")
    for row in board:
        print("|" + "".join(cell if cell != "_" else " " for cell in row) + "|")
    print("---------")


def check_winner(board, player):
    # Перевірка рядків, стовпців і діагоналей
    lines = []

    lines.extend(board)
    lines.extend([[board[0][c], board[1][c], board[2][c]] for c in range(3)])
    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    return any(line == [player, player, player] for line in lines)


def get_coordinates(board):
    while True:
        coordinates = input("Enter the coordinates: ").split()

        if len(coordinates) != 2:
            print("You should enter numbers!")
            continue

        try:
            row, column = map(int, coordinates)
        except ValueError:
            print("You should enter numbers!")
            continue

        if not (1 <= row <= 3 and 1 <= column <= 3):
            print("Coordinates should be from 1 to 3!")
            continue

        if board[row - 1][column - 1] != "_":
            print("This cell is occupied! Choose another one!")
            continue

        return row - 1, column - 1


def main():
    board = [["_", "_", "_"] for _ in range(3)]
    current_player = "X"

    print_board(board)

    while True:
        row, column = get_coordinates(board)
        board[row][column] = current_player
        print_board(board)

        if check_winner(board, current_player):
            print(f"{current_player} wins")
            break

        if all(cell != "_" for line in board for cell in line):
            print("Draw")
            break

        current_player = "0" if current_player == "X" else "X"


if __name__ == "__main__":
    main()