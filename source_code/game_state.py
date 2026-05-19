from board import Board
from constants import EMPTY, HUMAN, AI


class GameState:
    """Quản lý lượt chơi, lịch sử nước đi, trạng thái game."""

    STATE_PLAYING  = "playing"
    STATE_WIN      = "win"
    STATE_DRAW     = "draw"

    def __init__(self):
        self.board   = Board()
        self.current = HUMAN          # HUMAN đi trước
        self.state   = self.STATE_PLAYING
        self.history: list[tuple] = []   # [(r, c, player), ...]
        self.winner  = EMPTY

    # ── Đặt quân ────────────────────────────────────────────────────
    def place(self, r: int, c: int) -> bool:
        """Đặt quân của current player tại (r,c). Trả True nếu hợp lệ."""
        if self.state != self.STATE_PLAYING:
            return False
        if not self.board.is_empty(r, c):
            return False

        player = self.current
        self.board.set(r, c, player)
        self.history.append((r, c, player))

        if self.board.check_win(r, c, player):
            self.state  = self.STATE_WIN
            self.winner = player
        elif self.board.is_full():
            self.state = self.STATE_DRAW
        else:
            self.current = AI if player == HUMAN else HUMAN

        return True

    # ── Undo ─────────────────────────────────────────────────────────
    def undo(self) -> bool:
        """Hoàn tác 2 nước cuối (1 của Human + 1 của AI)."""
        if len(self.history) < 2:
            return False
        for _ in range(2):
            r, c, _ = self.history.pop()
            self.board.set(r, c, EMPTY)
        self.state   = self.STATE_PLAYING
        self.winner  = EMPTY
        self.board._winner = None
        self.board._winning_cells = []
        self.current = HUMAN
        return True

    # ── Reset ────────────────────────────────────────────────────────
    def reset(self):
        self.__init__()

    @property
    def is_over(self) -> bool:
        return self.state != self.STATE_PLAYING

    @property
    def last_move(self) -> tuple | None:
        if self.history:
            r, c, _ = self.history[-1]
            return (r, c)
        return None
