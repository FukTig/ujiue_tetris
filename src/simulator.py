"""ピース配置とライン消去のシミュレーション"""

from __future__ import annotations
from src.board import Board, COLS
from src.tetromino import Tetromino, TETROMINOES


def can_place(board: Board, blocks: list[tuple[int, int]], row: int, col: int) -> bool:
    """指定位置にピースを置けるか判定。(row, col) はピースの基準点のオフセット。"""
    for br, bc in blocks:
        r, c = row + br, col + bc
        if r < 0 or c < 0 or c >= COLS:
            return False
        if r >= board.rows:
            continue  # 盤面上端を超えるのは一時的にOK
        if board.grid[r][c] != 0:
            return False
    return True


def drop_piece(board: Board, blocks: list[tuple[int, int]], col: int) -> int | None:
    """ピースを上から落下させて着地する行を返す。置けなければ None。"""
    # 盤面の上端から落とす
    max_row = board.rows + 4  # 余裕を持って上から
    for start_row in range(max_row, -1, -1):
        if can_place(board, blocks, start_row, col):
            # ここから下に落とせるか試す
            land_row = start_row
            while land_row > 0 and can_place(board, blocks, land_row - 1, col):
                land_row -= 1
            # 最終位置で本当に置けるか確認
            if can_place(board, blocks, land_row, col):
                return land_row
    return None


def place_piece(board: Board, blocks: list[tuple[int, int]], row: int, col: int) -> Board:
    """ピースを盤面に配置（マーク2で）して新しいBoardを返す"""
    new_board = board.copy()
    for br, bc in blocks:
        r, c = row + br, col + bc
        # 必要に応じて盤面を拡張
        while r >= new_board.rows:
            new_board.grid.append([0] * COLS)
        new_board.grid[r][c] = 2
    return new_board


def get_all_placements(board: Board, tetromino: Tetromino) -> list[tuple[int, list[tuple[int, int]], int, int]]:
    """あるテトリミノの全配置パターンを返す。
    Returns: [(rotation_idx, blocks, land_row, col), ...]
    """
    placements: list[tuple[int, list[tuple[int, int]], int, int]] = []
    for rot_idx, blocks in enumerate(tetromino.rotations):
        max_col_offset = max(c for _, c in blocks)
        for col in range(COLS - max_col_offset):
            land_row = drop_piece(board, blocks, col)
            if land_row is not None:
                placements.append((rot_idx, blocks, land_row, col))
    return placements
