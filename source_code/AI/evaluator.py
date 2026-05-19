from constants import BOARD_SIZE, EMPTY, HUMAN, AI, WIN_LENGTH

class Evaluator:
    """
    Hàm đánh giá dùng chung cho MinimaxAI và AlphaBetaAI.
    - Quét cửa sổ trượt WIN_LENGTH ô theo 4 hướng, chỉ 1 lần duy nhất.
    - Mỗi cửa sổ tính điểm cho cả AI lẫn HUMAN cùng lúc.
    - Ưu tiên chặn: hệ số phòng thủ cao hơn tấn công.
    """
 
    def evaluate(self, board) -> int:
        score = 0
        for window in self._all_windows(board):
            score += self._score_window(window, AI)       # điểm tấn công
            score -= self._score_window(window, HUMAN)    # điểm phòng thủ
        return score
 
    # ── Nội bộ ──────────────────────────────────────────────────────
 
    def _score_window(self, window: list, player: int) -> int:
        """
        Trả về điểm cho player trong cửa sổ này.
        Nếu đối thủ đã có quân trong cửa sổ → 0 (không thể thắng).
        Hệ số phòng thủ (HUMAN 3 quân) cao hơn tấn công để ưu tiên chặn.
        """
        opponent = HUMAN if player == AI else AI
        if opponent in window:
            return 0
 
        count = window.count(player)
 
        if count == WIN_LENGTH:     return 100_000
        if count == WIN_LENGTH - 1: return 5_000 if player == HUMAN else 1_000
        if count == WIN_LENGTH - 2: return 100
        if count == 1:              return 10
        return 0
 
    def _all_windows(self, board) -> list:
        """Sinh tất cả cửa sổ WIN_LENGTH ô theo 4 hướng, chỉ 1 lần."""
        windows = []
        g = board.grid  # truy cập trực tiếp, tránh gọi get() nhiều lần
        n = BOARD_SIZE
        w = WIN_LENGTH
 
        for r in range(n):
            for c in range(n - w + 1):
                windows.append([g[r][c + i] for i in range(w)])      # ngang
                windows.append([g[c + i][r] for i in range(w)])      # dọc
 
        for r in range(n - w + 1):
            for c in range(n - w + 1):
                windows.append([g[r + i][c + i] for i in range(w)])  # chéo \
            for c in range(w - 1, n):
                windows.append([g[r + i][c - i] for i in range(w)])  # chéo /
 
        return windows