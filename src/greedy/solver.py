"""貪欲法ソルバー

戦略: 各ステップで「最も多くのラインを消せる配置」を選ぶ。
同点の場合は「消去後の盤面の高さが最も低くなる配置」→「穴が少ない配置」を優先。
"""

from __future__ import annotations
from src.board import Board
from src.tetromino import TETROMINOES
from src.simulator import get_all_placements, place_piece
from src.common import Step, SolveResult


def _evaluate(board: Board, blocks: list[tuple[int, int]], land_row: int, col: int) -> tuple[int, int, int]:
    """配置を評価。返り値: (消去ライン数（負）, 残り高さ, 穴の数)"""
    placed = place_piece(board, blocks, land_row, col)
    placed.normalize_marks()
    cleared = placed.clear_full_rows()
    height = placed.highest_block_row() + 1
    holes = 0
    for c in range(len(placed.grid[0]) if placed.grid else 0):
        block_found = False
        for r in range(len(placed.grid) - 1, -1, -1):
            if placed.grid[r][c] != 0:
                block_found = True
            elif block_found:
                holes += 1
    return (-len(cleared), height, holes)


def solve(board: Board, max_turns: int = 200) -> SolveResult:
    result = SolveResult(strategy_name="貪欲法")
    current = board.copy()

    for turn in range(1, max_turns + 1):
        if current.highest_block_row() < 0:
            result.success = True
            break

        best_score = None
        best_placement = None
        best_piece_name = None

        for name, tetromino in TETROMINOES.items():
            for rot_idx, blocks, land_row, col in get_all_placements(current, tetromino):
                score = _evaluate(current, blocks, land_row, col)
                if best_score is None or score < best_score:
                    best_score = score
                    best_placement = (rot_idx, blocks, land_row, col)
                    best_piece_name = name

        if best_placement is None:
            break

        rot_idx, blocks, land_row, col = best_placement
        board_after_place = place_piece(current, blocks, land_row, col)

        board_after_clear = board_after_place.copy()
        board_after_clear.normalize_marks()
        cleared_rows = board_after_clear.clear_full_rows()

        result.steps.append(Step(
            turn=turn,
            piece_name=best_piece_name,  # type: ignore
            rotation_idx=rot_idx,
            col=col,
            board_after_place=board_after_place,
            cleared_rows=cleared_rows,
            board_after_clear=board_after_clear,
        ))
        current = board_after_clear

    if current.highest_block_row() < 0:
        result.success = True

    return result
