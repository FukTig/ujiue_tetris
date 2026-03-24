"""共通データ構造と出力ユーティリティ"""

from __future__ import annotations
from dataclasses import dataclass, field
from src.board import Board


@dataclass
class Step:
    """1ステップの記録"""
    turn: int
    piece_name: str
    rotation_idx: int
    col: int  # 配置列（0始まり）
    board_after_place: Board  # ピース配置直後（@マーク付き）
    cleared_rows: list[int]  # 消去された行番号
    board_after_clear: Board  # 消去後の盤面


@dataclass
class SolveResult:
    """ソルバーの結果"""
    strategy_name: str = ""
    steps: list[Step] = field(default_factory=list)
    success: bool = False


def print_result(result: SolveResult, board: Board) -> None:
    """結果を統一フォーマットで出力"""
    print("=" * 50)
    print(f"【戦略: {result.strategy_name}】")
    print("=" * 50)
    print("【初期盤面】")
    print(board.format())
    print()

    for step in result.steps:
        print("=" * 50)
        print(f"【ターン {step.turn}】ピース: {step.piece_name}  "
              f"列: {step.col + 1}  回転: {step.rotation_idx}")
        print()
        print("▼ 配置後（@ = 今置いたピース）")
        print(step.board_after_place.format())
        print()

        if step.cleared_rows:
            row_nums = [r + 1 for r in step.cleared_rows]
            print(f"★ ライン消去！ 行: {row_nums}")
            print()
            print("▼ 消去後")
            print(step.board_after_clear.format())
            print()
        else:
            print("（ライン消去なし）")
            print()

    print("=" * 50)
    if result.success:
        print(f"全消去達成！ {len(result.steps)}ターン（{len(result.steps)}ピース）")
    else:
        print(f"{len(result.steps)}ターンで未達成")
        if result.steps:
            print("▼ 最終盤面")
            print(result.steps[-1].board_after_clear.format())
