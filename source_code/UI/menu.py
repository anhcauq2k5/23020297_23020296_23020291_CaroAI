import pygame
from constants import (
    MENU_W, MENU_H, FPS,
    ALGO_MINIMAX, ALGO_ALPHABETA,
    DEPTH_MIN, DEPTH_MAX, DEPTH_DEFAULT,
    C_MENU_BG, C_MENU_CARD, C_MENU_BORDER,
    C_TEXT_BRIGHT, C_TEXT_DIM, C_ACCENT, C_ACCENT2,
    C_BTN_NORMAL, C_BTN_HOVER, C_BTN_ACTIVE, C_BTN_TEXT,
    C_X_FILL, C_O_FILL,
)


def _load_font(size: int, bold=False) -> pygame.font.Font:
    try:
        return pygame.font.SysFont("Segoe UI", size, bold=bold)
    except Exception:
        return pygame.font.Font(None, size)


class MenuScreen:
    """Màn hình chọn thuật toán và độ sâu trước khi vào game."""

    def __init__(self, screen: pygame.Surface):
        self.screen  = screen
        self.clock   = pygame.time.Clock()
        self.algo    = ALGO_ALPHABETA
        self.depth   = DEPTH_DEFAULT
        self.running = True
        self.result  = None        # (algo, depth) hoặc None nếu quit

        self.font_title  = _load_font(42, bold=True)
        self.font_label  = _load_font(20, bold=True)
        self.font_small  = _load_font(16)
        self.font_depth  = _load_font(32, bold=True)
        self.font_sub    = _load_font(14)

    def run(self) -> tuple | None:
        while self.running:
            self._handle_events()
            self._draw()
            self.clock.tick(FPS)
        return self.result

    # ── Events ───────────────────────────────────────────────────────
    def _handle_events(self):
        mx, my = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_RETURN:
                    self._confirm()
                elif event.key == pygame.K_LEFT:
                    self.depth = max(DEPTH_MIN, self.depth - 1)
                elif event.key == pygame.K_RIGHT:
                    self.depth = min(DEPTH_MAX, self.depth + 1)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._on_click(mx, my)

    def _on_click(self, mx, my):
        # Nút thuật toán
        for algo, rect in self._algo_rects().items():
            if rect.collidepoint(mx, my):
                self.algo = algo

        # Nút giảm/tăng độ sâu
        minus_r, plus_r = self._depth_btn_rects()
        if minus_r.collidepoint(mx, my):
            self.depth = max(DEPTH_MIN, self.depth - 1)
        if plus_r.collidepoint(mx, my):
            self.depth = min(DEPTH_MAX, self.depth + 1)

        # Nút Start
        if self._start_rect().collidepoint(mx, my):
            self._confirm()

    def _confirm(self):
        self.result  = (self.algo, self.depth)
        self.running = False

    # ── Layout helpers ───────────────────────────────────────────────
    def _algo_rects(self) -> dict:
        cx = MENU_W // 2
        w, h = 170, 52
        gap  = 18
        y    = 230
        return {
            ALGO_MINIMAX:   pygame.Rect(cx - w - gap // 2, y, w, h),
            ALGO_ALPHABETA: pygame.Rect(cx + gap // 2,     y, w, h),
        }

    def _depth_btn_rects(self):
        cx, y = MENU_W // 2, 360
        return (
            pygame.Rect(cx - 110, y, 44, 44),   # minus
            pygame.Rect(cx +  66, y, 44, 44),   # plus
        )

    def _start_rect(self) -> pygame.Rect:
        w, h = 200, 54
        return pygame.Rect((MENU_W - w) // 2, MENU_H - 110, w, h)

    # ── Draw ─────────────────────────────────────────────────────────
    def _draw(self):
        mx, my = pygame.mouse.get_pos()
        s = self.screen
        s.fill(C_MENU_BG)

        # Card nền
        card = pygame.Rect(30, 20, MENU_W - 60, MENU_H - 40)
        pygame.draw.rect(s, C_MENU_CARD, card, border_radius=20)
        pygame.draw.rect(s, C_MENU_BORDER, card, 2, border_radius=20)

        # Tiêu đề
        self._draw_title(s)

        # Phần chọn thuật toán
        self._draw_section_label(s, "THUẬT TOÁN", MENU_H * 0 + 180)
        self._draw_algo_buttons(s, mx, my)

        # Phần độ sâu
        self._draw_section_label(s, "ĐỘ SÂU TÌM KIẾM", 320)
        self._draw_depth_control(s, mx, my)

        # Depth description
        desc = self._depth_desc()
        txt  = self.font_sub.render(desc, True, C_TEXT_DIM)
        s.blit(txt, (MENU_W // 2 - txt.get_width() // 2, 418))

        # Nút Start
        self._draw_start_button(s, mx, my)

        pygame.display.flip()

    def _draw_title(self, s):
        # XO lớn
        lbl = self.font_title.render("GOMOKU", True, C_TEXT_BRIGHT)
        s.blit(lbl, (MENU_W // 2 - lbl.get_width() // 2, 50))
        x_lbl = self.font_label.render("X", True, C_X_FILL)
        o_lbl = self.font_label.render("O", True, C_O_FILL)
        sub   = self.font_small.render("Human  vs  AI", True, C_TEXT_DIM)
        total_w = x_lbl.get_width() + 8 + sub.get_width() + 8 + o_lbl.get_width()
        cx = MENU_W // 2
        bx = cx - total_w // 2
        y  = 105
        s.blit(x_lbl, (bx, y))
        s.blit(sub,   (bx + x_lbl.get_width() + 6, y + 2))
        s.blit(o_lbl, (bx + x_lbl.get_width() + 6 + sub.get_width() + 6, y))

        # Divider
        pygame.draw.line(s, C_MENU_BORDER,
                         (80, 145), (MENU_W - 80, 145), 1)

    def _draw_section_label(self, s, text, y):
        lbl = self.font_sub.render(text, True, C_TEXT_DIM)
        s.blit(lbl, (MENU_W // 2 - lbl.get_width() // 2, y))

    def _draw_algo_buttons(self, s, mx, my):
        rects = self._algo_rects()
        for algo, rect in rects.items():
            active  = (self.algo == algo)
            hovered = rect.collidepoint(mx, my)
            if active:
                color  = C_BTN_ACTIVE
                border = C_ACCENT
                tc     = (255, 255, 255)
            elif hovered:
                color  = C_BTN_HOVER
                border = C_ACCENT
                tc     = C_BTN_TEXT
            else:
                color  = C_BTN_NORMAL
                border = C_MENU_BORDER
                tc     = C_TEXT_DIM

            pygame.draw.rect(s, color,  rect, border_radius=10)
            pygame.draw.rect(s, border, rect, 2, border_radius=10)
            lbl = self.font_label.render(algo, True, tc)
            s.blit(lbl, (rect.centerx - lbl.get_width() // 2,
                         rect.centery - lbl.get_height() // 2))

    def _draw_depth_control(self, s, mx, my):
        minus_r, plus_r = self._depth_btn_rects()
        cx, cy = MENU_W // 2, 382

        for btn_r, symbol in ((minus_r, "−"), (plus_r, "+")):
            hov   = btn_r.collidepoint(mx, my)
            color = C_BTN_HOVER if hov else C_BTN_NORMAL
            pygame.draw.rect(s, color,       btn_r, border_radius=8)
            pygame.draw.rect(s, C_MENU_BORDER, btn_r, 2, border_radius=8)
            lbl = self.font_depth.render(symbol, True, C_ACCENT)
            s.blit(lbl, (btn_r.centerx - lbl.get_width() // 2,
                         btn_r.centery - lbl.get_height() // 2))

        # Số độ sâu
        num = self.font_depth.render(str(self.depth), True, C_TEXT_BRIGHT)
        s.blit(num, (cx - num.get_width() // 2, cy - num.get_height() // 2))

        # Bar minh hoạ
        bar_w = 180
        bx    = cx - bar_w // 2
        by    = cy + 28
        pygame.draw.rect(s, C_BTN_NORMAL, (bx, by, bar_w, 6), border_radius=3)
        filled = int(bar_w * (self.depth - DEPTH_MIN) / (DEPTH_MAX - DEPTH_MIN))
        if filled > 0:
            pygame.draw.rect(s, C_ACCENT, (bx, by, filled, 6), border_radius=3)

    def _depth_desc(self) -> str:
        descs = {
            1: "Rất nhanh – AI yếu",
            2: "Nhanh – AI cơ bản",
            3: "Cân bằng (khuyến nghị)",
            4: "Khá chậm – AI mạnh hơn",
            5: "Chậm – AI mạnh",
            6: "Rất chậm – AI rất mạnh",
        }
        return descs.get(self.depth, "")

    def _draw_start_button(self, s, mx, my):
        rect = self._start_rect()
        hov  = rect.collidepoint(mx, my)
        col  = C_ACCENT2 if hov else (180, 70, 55)
        pygame.draw.rect(s, col,  rect, border_radius=14)
        pygame.draw.rect(s, (255, 140, 120), rect, 2, border_radius=14)
        lbl = self.font_label.render("BẮT ĐẦU", True, (255, 255, 255))
        s.blit(lbl, (rect.centerx - lbl.get_width() // 2,
                     rect.centery - lbl.get_height() // 2))

        hint = self.font_sub.render("hoặc nhấn Enter", True, C_TEXT_DIM)
        s.blit(hint, (MENU_W // 2 - hint.get_width() // 2, rect.bottom + 8))
