import argparse

if __package__:
    from .connect_four.board import BoardModel
    from .connect_four.config import GameConfig
else:
    from connect_four.board import BoardModel
    from connect_four.config import GameConfig


def show_board(board):
    symbols = ".XO"
    for row in board.grid:
        print(" ".join(f"{symbols[cell]:>2}" for cell in row))
    print(" ".join(f"{col:2}" for col in range(1, board.cols + 1)))


def main():
    parser = argparse.ArgumentParser(description="Two-player Connect Four")
    parser.add_argument("--rows", type=int, default=6)
    parser.add_argument("--cols", type=int, default=7)
    parser.add_argument("--connect", type=int, default=4)
    args = parser.parse_args()
    try:
        board = BoardModel(GameConfig(args.rows, args.cols, args.connect))
    except ValueError as error:
        parser.error(str(error))

    print(f"Connect {board.connect_n}. Player 1: X, Player 2: O.")
    show_board(board)
    while board.winner is None:
        try:
            move = input(f"Player {board.current_player}, column (q to quit): ")
        except (EOFError, KeyboardInterrupt):
            return
        if move.strip().lower() == "q":
            return
        try:
            col = int(move) - 1
        except ValueError:
            print("Enter a column number.")
            continue
        if board.drop_piece(col) is None:
            print("Choose an open column.")
            continue
        show_board(board)

    if board.winner == 0:
        print("Draw.")
    else:
        print(f"Player {board.winner} wins!")


if __name__ == "__main__":
    main()
