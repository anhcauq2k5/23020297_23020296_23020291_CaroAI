import numpy as np
from constants import BOARD_SIZE, EMPTY, WIN_LENGTH


class Board:
    """Quản lý ma trận bàn cờ và logic kiểm tra thắng/thua."""

    DIRECTIONS = [(0, 1), (1, 0), (1, 1), (1, -1)]   # ngang, dọc, ché  o /, chéo \

    def __init__(self):
        self.grid = np.zeros((BOARD_SIZE, BOARD_SIZE), dtype=np.int8)
        self._winner = None
        self._winning_cells: list[tuple] = []

    # ── Truy cập ────────────────────────────────────────────────────
    def get(self, r: int, c: int) -> int:
        return int(self.grid[r, c])

    def set(self, r: int, c: int, player: int):
        self.grid[r, c] = player

    def is_empty(self, r: int, c: int) -> bool:
        return self.grid[r, c] == EMPTY

    def is_full(self) -> bool:
        return not np.any(self.grid == EMPTY)

    # ── Nước đi hợp lệ ─────────────────────────────────────────────
    def valid_moves(self) -> list[tuple]:
        """Trả về các ô trống có quân cờ lân cận (trong vòng 2 ô)."""
        if not np.any(self.grid != EMPTY):
            center = BOARD_SIZE // 2
            return [(center, center)]

        neighbors = set()
        rows, cols = np.where(self.grid != EMPTY)
        for r, c in zip(rows, cols):
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE:
                        if self.grid[nr, nc] == EMPTY:
                            neighbors.add((nr, nc))
        return list(neighbors)

    # ── Kiểm tra thắng ─────────────────────────────────────────────
    def check_win(self, r: int, c: int, player: int) -> bool:
        """Kiểm tra player vừa đặt quân tại (r,c) có thắng không."""
        for dr, dc in self.DIRECTIONS:
            cells = self._get_line(r, c, dr, dc, player)
            if len(cells) >= WIN_LENGTH:
                self._winner = player
                self._winning_cells = cells[:WIN_LENGTH]
                return True
        return False

    def _get_line(self, r, c, dr, dc, player) -> list[tuple]:
        """Đếm số quân liên tiếp của player qua (r,c) theo hướng (dr,dc)."""
        cells = [(r, c)]
        for sign in (1, -1):
            nr, nc = r + sign * dr, c + sign * dc
            while 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and self.grid[nr, nc] == player:
                cells.append((nr, nc))
                nr += sign * dr
                nc += sign * dc
        return cells

    @property
    def winner(self):
        return self._winner

    @property
    def winning_cells(self):
        return self._winning_cells

    # ── Đếm pattern (dùng cho hàm đánh giá) ────────────────────────
    def count_pattern(self, r: int, c: int, player: int, length: int) -> int:
        """Đếm số hướng mà player có >= length quân liên tiếp qua (r,c)."""
        count = 0
        for dr, dc in self.DIRECTIONS:
            if len(self._get_line(r, c, dr, dc, player)) >= length:
                count += 1
        return count

    # ── Clone (dùng cho AI) ─────────────────────────────────────────
    def clone(self) -> "Board":
        new_board = Board()
        new_board.grid = self.grid.copy()
        return new_board

    def __repr__(self):
        symbols = {0: ".", 1: "X", 2: "O"}
        rows = ["  " + " ".join(str(c) for c in range(BOARD_SIZE))]
        for i, row in enumerate(self.grid):
            rows.append(f"{i:2d} " + " ".join(symbols[v] for v in row))
        return "\n".join(rows)
