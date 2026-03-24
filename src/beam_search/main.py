"""ビームサーチ法シミュレーター"""

import sys
from pathlib import Path
from src.board import Board
from src.common import print_result
from src.beam_search.solver import solve


def main() -> None:
    beam_width = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    data_path = Path(__file__).parents[2] / "data" / "initial_board.txt"
    board = Board.from_file(data_path)
    print(f"ビーム幅: {beam_width}")
    print()
    result = solve(board, beam_width=beam_width)
    print_result(result, board)


if __name__ == "__main__":
    main()
