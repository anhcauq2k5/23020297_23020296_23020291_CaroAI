# ── Kích thước bàn cờ ──────────────────────────────────────────────
BOARD_SIZE      = 9          # 15x15
WIN_LENGTH      = 4           # 4 quân liên tiếp là thắng
CELL_SIZE       = 48          # pixel mỗi ô
MARGIN          = 40          # lề bàn cờ
 
# ── Kích thước cửa sổ ──────────────────────────────────────────────
BOARD_PX        = CELL_SIZE * BOARD_SIZE   # board dạng ô: 15 ô × CELL_SIZE
SIDEBAR_W       = 260
WINDOW_W        = BOARD_PX + MARGIN * 2 + SIDEBAR_W
WINDOW_H        = BOARD_PX + MARGIN * 2
MENU_W          = 520
MENU_H          = 560
 
# ── FPS ────────────────────────────────────────────────────────────
FPS             = 60
 
# ── Người chơi ─────────────────────────────────────────────────────
EMPTY  = 0
HUMAN  = 1   # X
AI     = 2   # O
 
# ── Màu sắc (R, G, B) ──────────────────────────────────────────────
C_BG            = (15,  17,  26)
C_BOARD_BG      = (24,  28,  42)
C_LINE          = (55,  62,  90)
C_LINE_HOVER    = (100, 110, 160)
C_GRID_DOT      = (80,  90, 130)
 
C_X_FILL        = (235,  80,  80)
C_X_SHADOW      = (120,  30,  30)
C_O_FILL        = ( 60, 180, 240)
C_O_SHADOW      = ( 20,  80, 120)
 
C_WIN_GLOW      = (255, 220,  50)
C_WIN_LINE      = (255, 200,  30)
 
C_SIDEBAR_BG    = (18,  22,  36)
C_SIDEBAR_BORDER= (50,  60,  95)
C_TEXT_BRIGHT   = (220, 225, 255)
C_TEXT_DIM      = (110, 120, 170)
C_ACCENT        = ( 90, 160, 255)
C_ACCENT2       = (240, 100,  80)
 
C_BTN_NORMAL    = ( 35,  42,  70)
C_BTN_HOVER     = ( 55,  68, 115)
C_BTN_ACTIVE    = ( 70, 130, 220)
C_BTN_TEXT      = (200, 210, 255)
 
C_MENU_BG       = (12,  14,  22)
C_MENU_CARD     = (22,  26,  44)
C_MENU_BORDER   = (50,  60, 100)
 
# ── AI config ──────────────────────────────────────────────────────
ALGO_MINIMAX    = "Minimax"
ALGO_ALPHABETA  = "Alpha-Beta"
DEPTH_MIN       = 1
DEPTH_MAX       = 6
DEPTH_DEFAULT   = 3
 
# ── Điểm đánh giá ──────────────────────────────────────────────────
SCORE_WIN       = 1_000_000
SCORE_4         = 50_000
SCORE_3         = 5_000
SCORE_2         = 500
SCORE_1         = 50