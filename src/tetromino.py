"""テトリミノの定義（7種 × 4回転）

座標は (row, col) で表現。row は上方向が正（盤面の行番号と一致）。
各テトリミノの基準点は左下寄りに配置。
"""

from typing import NamedTuple


class Tetromino(NamedTuple):
    name: str
    # 各回転状態のブロック相対座標 (row, col) のリスト
    rotations: list[list[tuple[int, int]]]


def _rotate_90(blocks: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """90度時計回りに回転: (r, c) -> (-c, r) して正規化"""
    rotated = [(-c, r) for r, c in blocks]
    min_r = min(r for r, c in rotated)
    min_c = min(c for r, c in rotated)
    return sorted((r - min_r, c - min_c) for r, c in rotated)


def _make_rotations(blocks: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    """4回転分を生成（重複除去）"""
    rotations: list[list[tuple[int, int]]] = []
    current = sorted(blocks)
    for _ in range(4):
        if current not in rotations:
            rotations.append(current)
        current = _rotate_90(current)
    return rotations


# 各テトリミノの初期形状（回転0）
# 座標は (row, col)、左下を (0,0) とする
_SHAPES: dict[str, list[tuple[int, int]]] = {
    "I": [(0, 0), (0, 1), (0, 2), (0, 3)],
    "O": [(0, 0), (0, 1), (1, 0), (1, 1)],
    "T": [(0, 0), (0, 1), (0, 2), (1, 1)],
    "S": [(0, 0), (0, 1), (1, 1), (1, 2)],
    "Z": [(0, 1), (0, 2), (1, 0), (1, 1)],
    "J": [(0, 0), (0, 1), (0, 2), (1, 0)],
    "L": [(0, 0), (0, 1), (0, 2), (1, 2)],
}

TETROMINOES: dict[str, Tetromino] = {
    name: Tetromino(name=name, rotations=_make_rotations(blocks))
    for name, blocks in _SHAPES.items()
}
