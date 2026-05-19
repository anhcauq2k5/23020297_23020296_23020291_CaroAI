# Gomoku 4-in-a-row  🎮

Human (X) vs AI (O) — 4 quân liên tiếp là thắng, **không** xét luật chặn hai đầu.

## Cài đặt & chạy

```bash
pip install pygame numpy
python main.py
```

## Cấu trúc project

```
gomoku/
├── main.py                   # Entry point & game loop
├── requirements.txt
├── game/
│   ├── constants.py          # Hằng số toàn cục
│   ├── board.py              # Class Board  – logic bàn cờ
│   └── game_state.py         # Class GameState – trạng thái game
├── ai/
│   ├── evaluator.py          # Class Evaluator – hàm đánh giá DÙNG CHUNG
│   ├── minimax.py            # Class MinimaxAI
│   └── alphabeta.py          # Class AlphaBetaAI
└── ui/
    ├── menu.py               # Class MenuScreen – chọn thuật toán/độ sâu
    └── board_renderer.py     # Class BoardRenderer – vẽ game
```

## Tính năng

| Tính năng | Mô tả |
|---|---|
| Thuật toán | Minimax hoặc Alpha-Beta Pruning |
| Hàm đánh giá | Dùng chung (`Evaluator`) cho cả hai thuật toán |
| Độ sâu | Chọn từ 1 đến 6 (mặc định 3) |
| Hover preview | Hiện quân cờ mờ trước khi đặt |
| Hoàn tác | Nút Undo hoàn tác 2 nước (Human + AI) |
| AI thread | AI chạy trên thread riêng, UI không bị đơ |
| Stats | Hiển thị số nodes AI đã duyệt |

## Điều khiển

| Phím / Click | Hành động |
|---|---|
| Click vào ô | Đặt quân (khi đến lượt Human) |
| `U` | Hoàn tác |
| `R` | Ván mới |
| `ESC` | Về menu |

## Thiết kế OOP

- **`Evaluator`** được inject vào `MinimaxAI` và `AlphaBetaAI` — đảm bảo **cùng hàm đánh giá**.
- **`Board`** không biết gì về AI hay UI (separation of concerns).
- **`BoardRenderer`** chỉ lo vẽ, không chứa logic game.
- **`main.py`** là orchestrator: khởi tạo các object và kết nối chúng.
