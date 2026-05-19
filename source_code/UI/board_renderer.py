import pygame
from game_state import GameState
from constants import (
    BOARD_SIZE, CELL_SIZE, MARGIN, BOARD_PX, SIDEBAR_W, WINDOW_W, WINDOW_H,
    HUMAN, AI, EMPTY,
    C_BG, C_BOARD_BG, C_LINE, C_X_FILL, C_X_SHADOW, C_O_FILL, C_O_SHADOW,
    C_WIN_LINE, C_WIN_GLOW, C_SIDEBAR_BG, C_SIDEBAR_BORDER,
    C_TEXT_BRIGHT, C_TEXT_DIM, C_ACCENT, C_ACCENT2,
    C_BTN_NORMAL, C_BTN_HOVER, C_BTN_TEXT, C_MENU_BORDER,
    ALGO_ALPHABETA,
)

BTN_RESTART = "restart"
BTN_MENU    = "menu"
BTN_UNDO    = "undo"

def _font(size, bold=False):
    try:    return pygame.font.SysFont("Segoe UI", size, bold=bold)
    except: return pygame.font.Font(None, size)

class BoardRenderer:
    def __init__(self, screen: pygame.Surface):
        self.screen     = screen
        self._btn_rects = {}
        self._tick      = 0

        self.f_big    = _font(26, True)
        self.f_med    = _font(18, True)
        self.f_small  = _font(14)
        self.f_label  = _font(13)
        self.f_tiny   = _font(12)
        self.f_status = _font(22, True)

    # Thêm ai_score và ai_time vào tham số
    def render(self, gs: GameState, algo: str, depth: int,
               ai_thinking: bool, ai_nodes: int, ai_score: int = 0, ai_time: float = 0.0):
        self._tick += 1
        self.screen.fill(C_BG)
        self._draw_board(gs)
        self._draw_sidebar(gs, algo, depth, ai_thinking, ai_nodes, ai_score, ai_time)
        pygame.display.flip()

    def get_button_at(self, pos):
        for key, rect in self._btn_rects.items():
            if rect.collidepoint(pos):
                return key
        return None

    def _draw_board(self, gs: GameState):
        s = self.screen
        pygame.draw.rect(s, C_BOARD_BG, (MARGIN, MARGIN, BOARD_PX, BOARD_PX))

        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                rx = MARGIN + c * CELL_SIZE
                ry = MARGIN + r * CELL_SIZE
                pygame.draw.rect(s, C_LINE, (rx, ry, CELL_SIZE, CELL_SIZE), 1)

        if gs.last_move:
            lr, lc = gs.last_move
            pygame.draw.rect(s, C_ACCENT2,
                (MARGIN + lc * CELL_SIZE + 1, MARGIN + lr * CELL_SIZE + 1,
                 CELL_SIZE - 2, CELL_SIZE - 2), 2)

        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                v = gs.board.get(r, c)
                cx, cy = self._cell_center(r, c)
                if v == HUMAN:
                    self._draw_x(s, cx, cy)
                elif v == AI:
                    self._draw_o(s, cx, cy)

        if gs.is_over and gs.state == gs.STATE_WIN:
            self._draw_win_line(s, gs)

    def _draw_x(self, s, cx, cy):
        d    = CELL_SIZE // 2 - 8
        surf = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
        pygame.draw.line(surf, (*C_X_SHADOW, 180), (d+2, d+2), (CELL_SIZE-d+2, CELL_SIZE-d+2), 4)
        pygame.draw.line(surf, (*C_X_SHADOW, 180), (CELL_SIZE-d+2, d+2), (d+2, CELL_SIZE-d+2), 4)
        pygame.draw.line(surf, C_X_FILL, (d, d), (CELL_SIZE-d, CELL_SIZE-d), 4)
        pygame.draw.line(surf, C_X_FILL, (CELL_SIZE-d, d), (d, CELL_SIZE-d), 4)
        s.blit(surf, (cx - CELL_SIZE // 2, cy - CELL_SIZE // 2))

    def _draw_o(self, s, cx, cy):
        r    = CELL_SIZE // 2 - 7
        half = CELL_SIZE // 2
        surf = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(surf, (*C_O_SHADOW, 180), (half+2, half+2), r, 4)
        pygame.draw.circle(surf, C_O_FILL,           (half,   half),   r, 4)
        s.blit(surf, (cx - half, cy - half))

    def _draw_win_line(self, s, gs: GameState):
        cells = gs.board.winning_cells
        if len(cells) < 2:
            return
        for r, c in cells:
            surf = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
            surf.fill((*C_WIN_GLOW, 60))
            s.blit(surf, (MARGIN + c * CELL_SIZE, MARGIN + r * CELL_SIZE))
        x0, y0 = self._cell_center(*cells[0])
        x1, y1 = self._cell_center(*cells[-1])
        pygame.draw.line(s, C_WIN_LINE, (x0, y0), (x1, y1), 4)

    # Cập nhật hiển thị Sidebar
    def _draw_sidebar(self, gs: GameState, algo: str, depth: int,
                      ai_thinking: bool, ai_nodes: int, ai_score: int, ai_time: float):
        s  = self.screen
        sx = BOARD_PX + MARGIN * 2
        pygame.draw.rect(s, C_SIDEBAR_BG, (sx, 0, SIDEBAR_W, WINDOW_H))
        pygame.draw.line(s, C_SIDEBAR_BORDER, (sx, 0), (sx, WINDOW_H), 1)

        cx = sx + SIDEBAR_W // 2
        x  = sx + 18
        y  = 22

        lbl = self.f_big.render("GOMOKU", True, C_TEXT_BRIGHT)
        s.blit(lbl, (cx - lbl.get_width() // 2, y));  y += 34
        sub = self.f_tiny.render("4 quân liên tiếp là thắng", True, C_TEXT_DIM)
        s.blit(sub, (cx - sub.get_width() // 2, y));  y += 24
        pygame.draw.line(s, C_SIDEBAR_BORDER, (sx+12, y), (sx+SIDEBAR_W-12, y), 1); y += 14

        self._kv(s, x, y, "Thuật toán", algo,
                 C_ACCENT if algo == ALGO_ALPHABETA else C_O_FILL); y += 26
        self._kv(s, x, y, "Độ sâu", str(depth), C_TEXT_BRIGHT);    y += 26
        pygame.draw.line(s, C_SIDEBAR_BORDER, (sx+12, y), (sx+SIDEBAR_W-12, y), 1); y += 14

        y = self._draw_status(s, cx, y, gs, ai_thinking); y += 10

        # Bổ sung in thông số thực nghiệm lên Sidebar
        if ai_nodes > 0:
            self._kv(s, x, y, "Nodes duyệt", f"{ai_nodes:,}", C_TEXT_DIM); y += 22
            
            # Cân chỉnh màu của Score (Dương: Xanh, Âm: Đỏ)
            score_color = (100, 255, 100) if ai_score > 0 else ((255, 100, 100) if ai_score < 0 else C_TEXT_BRIGHT)
            self._kv(s, x, y, "Điểm (Score)", f"{ai_score:,}", score_color); y += 22
            
            self._kv(s, x, y, "Thời gian", f"{ai_time:.1f} ms", C_TEXT_BRIGHT); y += 22
            
        pygame.draw.line(s, C_SIDEBAR_BORDER, (sx+12, y), (sx+SIDEBAR_W-12, y), 1); y += 14
        self._draw_buttons(s, sx, y)

    def _draw_status(self, s, cx, y, gs: GameState, ai_thinking: bool):
        if gs.state == gs.STATE_WIN:
            txt = "Bạn thắng!" if gs.winner == HUMAN else "AI thắng!"
            col = C_X_FILL   if gs.winner == HUMAN else C_O_FILL
            lbl = self.f_status.render(txt, True, col)
        elif gs.state == gs.STATE_DRAW:
            lbl = self.f_status.render("Hòa!", True, C_TEXT_DIM)
        elif ai_thinking:
            dots = "." * (1 + (self._tick // 12) % 4)
            lbl  = self.f_med.render(f"AI đang nghĩ{dots}", True, C_O_FILL)
        else:
            txt = "Lượt của bạn (X)" if gs.current == HUMAN else "Lượt AI (O)"
            col = C_X_FILL if gs.current == HUMAN else C_O_FILL
            lbl = self.f_med.render(txt, True, col)
        s.blit(lbl, (cx - lbl.get_width() // 2, y))
        return y + lbl.get_height() + 10

    def _draw_buttons(self, s, sx, y):
        bw, bh = SIDEBAR_W - 36, 42
        bx     = sx + 18
        mx, my = pygame.mouse.get_pos()
        self._btn_rects.clear()
        for i, (key, label) in enumerate([
            (BTN_RESTART, "Ván mới"),
            (BTN_MENU,    "Menu"),
        ]):
            rect  = pygame.Rect(bx, y + i * 52, bw, bh)
            color = C_BTN_HOVER if rect.collidepoint(mx, my) else C_BTN_NORMAL
            pygame.draw.rect(s, color,         rect, border_radius=8)
            pygame.draw.rect(s, C_MENU_BORDER, rect, 1, border_radius=8)
            lbl = self.f_small.render(label, True, C_BTN_TEXT)
            s.blit(lbl, (rect.centerx - lbl.get_width()  // 2,
                         rect.centery - lbl.get_height() // 2))
            self._btn_rects[key] = rect

    def _kv(self, s, x, y, key, val, val_color):
        s.blit(self.f_label.render(key + ":", True, C_TEXT_DIM), (x, y))
        s.blit(self.f_label.render(val,        True, val_color),  (x + 110, y))

    @staticmethod
    def _cell_center(r, c):
        return (MARGIN + c * CELL_SIZE + CELL_SIZE // 2,
                MARGIN + r * CELL_SIZE + CELL_SIZE // 2)

    @staticmethod
    def px_to_cell(x, y):
        c = (x - MARGIN) // CELL_SIZE
        r = (y - MARGIN) // CELL_SIZE
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
            return r, c
        return None