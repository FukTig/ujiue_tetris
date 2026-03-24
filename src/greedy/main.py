"""貪欲法シミュレーター"""

from pathlib import Path
from src.board import Board
from src.common import print_result
from src.greedy.solver import solve


def main() -> None:
    data_path = Path(__file__).parents[2] / "data" / "initial_board.txt"
    board = Board.from_file(data_path)
    result = solve(board)
    print_result(result, board)


if __name__ == "__main__":
    main()
