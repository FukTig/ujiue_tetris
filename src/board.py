"""テトリス盤面の表現と操作"""

from __future__ import annotations
import copy
from pathlib import Path


COLS = 10


class Board:
    """盤面クラス。grid[row] で行にアクセス。row=0 が最下段（行1）。"""

    def __init__(self, grid: list[list[int]]) -> None:
        # grid[row][col]: 0=空, 1=既存ブロック, 2=今置いたピース
        self.grid = grid

    @property
    def rows(self) -> int:
        return len(self.grid)

    def copy(self) -> Board:
        return Board(copy.deepcopy(self.grid))

    @classmethod
    def from_file(cls, path: str | Path) -> Board:
        """ファイルから盤面を読み込む。ファイルは上から下へ記述（最上段が1行目）。"""
        lines = Path(path).read_text().strip().split("\n")
        grid: list[list[int]] = []
        # ファイルの最終行=最下段(row=0)、最初の行=最上段
        for line in reversed(lines):
            row = [1 if c == "#" else 0 for c in line.strip()]
            assert len(row) == COLS, f"列数が{COLS}ではありません: {len(row)}"
            grid.append(row)
        return cls(grid)

    def is_empty(self) -> bool:
        """盤面が全て空かどうか"""
        return all(cell == 0 for row in self.grid for cell in row)

    def highest_block_row(self) -> int:
        """ブロックがある最も高い行のインデックスを返す。空なら-1。"""
        for r in range(self.rows - 1, -1, -1):
            if any(cell != 0 for cell in self.grid[r]):
                return r
        return -1

    def is_row_full(self, row: int) -> bool:
        return all(cell != 0 for cell in self.grid[row])

    def clear_full_rows(self) -> list[int]:
        """埋まった行を消去し、消去した行番号（元のrow index）を返す"""
        full_rows = [r for r in range(self.rows) if self.is_row_full(r)]
        if not full_rows:
            return []
        new_grid = [row for r, row in enumerate(self.grid) if r not in full_rows]
        self.grid = new_grid
        return full_rows

    def normalize_marks(self) -> None:
        """ピースマーク(2)を通常ブロック(1)に戻す"""
        for row in self.grid:
            for c in range(len(row)):
                if row[c] == 2:
                    row[c] = 1

    def format(self, show_row_numbers: bool = True) -> str:
        """盤面を文字列で表示。row番号は1始まり（最下段=1）。
        0='.', 1='#', 2='@'（配置したピース）"""
        char_map = {0: ".", 1: "#", 2: "@"}
        lines: list[str] = []
        top = self.highest_block_row()
        if top < 0:
            # 盤面が空
            lines.append("（空）")
            return "\n".join(lines)
        for r in range(top, -1, -1):
            row_str = " ".join(char_map[cell] for cell in self.grid[r])
            if show_row_numbers:
                lines.append(f"{r + 1:>3} | {row_str}")
            else:
                lines.append(row_str)
        if show_row_numbers:
            lines.append("    +" + "-" * 21)
            lines.append("      " + " ".join(str(i) for i in range(1, COLS + 1)))
        return "\n".join(lines)
