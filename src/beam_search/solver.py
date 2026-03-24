"""ビームサーチ法ソルバー

戦略: 各ステップで上位 beam_width 個の候補を保持しながら探索。
貪欲法より広い探索空間を見ることで、より良い解を見つける。
"""

from __future__ import annotations
from dataclasses import dataclass, field
from src.board import Board, COLS
from src.tetromino import TETROMINOES
from src.simulator import get_all_placements, place_piece
from src.common import Step, SolveResult


@dataclass
class SearchState:
    """探索中の状態"""
    board: Board
    steps: list[Step] = field(default_factory=list)
    total_score: float = 0.0


def _evaluate(board: Board, blocks: list[tuple[int, int]], land_row: int, col: int) -> tuple[float, int, Board, list[int]]:
    """配置を評価。返り値: (スコア, 消去ライン数, 消去後盤面, 消去行リスト)
    スコアが低いほど良い。
    """
    placed = place_piece(board, blocks, land_row, col)
    after = placed.copy()
    after.normalize_marks()
    cleared = after.clear_full_rows()
    lines_cleared = len(cleared)

    height = after.highest_block_row() + 1

    # 穴のカウント
    holes = 0
    cols_count = len(after.grid[0]) if after.grid else 0
    for c in range(cols_count):
        block_found = False
        for r in range(len(after.grid) - 1, -1, -1):
            if after.grid[r][c] != 0:
                block_found = True
            elif block_found:
                holes += 1

    # 列高さの凹凸（バンピネス）
    col_heights: list[int] = []
    for c in range(cols_count):
        h = 0
        for r in range(len(after.grid) - 1, -1, -1):
            if after.grid[r][c] != 0:
                h = r + 1
                break
        col_heights.append(h)

    bumpiness = sum(abs(col_heights[i] - col_heights[i + 1]) for i in range(len(col_heights) - 1))

    # 重み付きスコア（低い方が良い）
    score = (
        -lines_cleared * 100  # ライン消去を最重視
        + height * 3          # 高さを低く
        + holes * 8           # 穴を少なく
        + bumpiness * 1       # 凹凸を少なく
    )

    return (score, lines_cleared, after, cleared)


def solve(board: Board, beam_width: int = 30, max_turns: int = 200) -> SolveResult:
    """ビームサーチでソルブ"""
    initial_state = SearchState(board=board.copy())
    beam: list[SearchState] = [initial_state]

    for turn in range(1, max_turns + 1):
        # 完了チェック
        for state in beam:
            if state.board.highest_block_row() < 0:
                result = SolveResult(
                    strategy_name=f"ビームサーチ（幅{beam_width}）",
                    steps=state.steps,
                    success=True,
                )
                return result

        candidates: list[SearchState] = []

        for state in beam:
            if state.board.highest_block_row() < 0:
                candidates.append(state)
                continue

            for name, tetromino in TETROMINOES.items():
                for rot_idx, blocks, land_row, col in get_all_placements(state.board, tetromino):
                    score, lines_cleared, board_after_clear, cleared_rows = _evaluate(
                        state.board, blocks, land_row, col
                    )

                    board_after_place = place_piece(state.board, blocks, land_row, col)

                    step = Step(
                        turn=turn,
                        piece_name=name,
                        rotation_idx=rot_idx,
                        col=col,
                        board_after_place=board_after_place,
                        cleared_rows=cleared_rows,
                        board_after_clear=board_after_clear,
                    )

                    new_state = SearchState(
                        board=board_after_clear,
                        steps=state.steps + [step],
                        total_score=state.total_score + score,
                    )
                    candidates.append(new_state)

        if not candidates:
            break

        # スコアでソートして上位beam_width個を残す
        candidates.sort(key=lambda s: s.total_score)
        beam = candidates[:beam_width]

    # 最良の結果を返す
    best = min(beam, key=lambda s: (s.board.highest_block_row(), s.total_score))
    return SolveResult(
        strategy_name=f"ビームサーチ（幅{beam_width}）",
        steps=best.steps,
        success=best.board.highest_block_row() < 0,
    )
