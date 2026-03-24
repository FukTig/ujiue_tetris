"""テトリスクリアシミュレーター - エントリポイント

使い方:
  python main.py greedy          # 貪欲法
  python main.py beam [幅]       # ビームサーチ（デフォルト幅30）
"""

import sys
from pathlib import Path
from src.board import Board
from src.common import print_result


def main() -> None:
    strategy = sys.argv[1] if len(sys.argv) > 1 else "greedy"
    data_path = Path(__file__).parent / "data" / "initial_board.txt"
    board = Board.from_file(data_path)

    if strategy == "greedy":
        from src.greedy.solver import solve
        result = solve(board)
    elif strategy == "beam":
        from src.beam_search.solver import solve
        beam_width = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        print(f"ビーム幅: {beam_width}")
        print()
        result = solve(board, beam_width=beam_width)
    else:
        print(f"不明な戦略: {strategy}")
        print("使い方: python main.py [greedy|beam] [ビーム幅]")
        sys.exit(1)

    print_result(result, board)


if __name__ == "__main__":
    main()
