# Cờ Caro AI

Trò chơi Cờ Caro (Gomoku) với AI thông minh được xây dựng từ **minimax** và **alpha-beta pruning**. Một codebase nhỏ gọn nhưng mạnh mẽ để chơi 4 quân liên tiếp với đối thủ thông minh.

---

## Để những người muốn chơi ngay

Chỉ cần chạy:

```bash
python main.py
```

Game sẽ khởi động với menu để bạn chọn mức độ khó.

---

## Cấu trúc dự án

| Đường dẫn | Chức năng |
|----------|----------|
| `main.py` | Điểm vào: chạy `python main.py` từ thư mục gốc |
| `constants.py` | Cấu hình toàn cục: kích thước board, màu sắc, điểm số |
| `board.py` | Trạng thái board, nước đi hợp lệ, kiểm tra thắng |
| `game_state.py` | Luồng game: lượt chơi, lịch sử, hoàn tác |
| `board_renderer.py` | Vẽ giao diện Pygame, hiển thị thống kê |
| `menu.py` | Màn hình menu: chọn thuật toán và độ sâu |
| `AI/evaluator.py` | Hàm đánh giá heuristic cho các vị trí board |
| `AI/minimax.py` | Thuật toán Minimax |
| `AI/alphabeta.py` | Alpha-beta pruning (Minimax tối ưu) |

---

## Cách sử dụng

### 1. Cài đặt

Cài đặt các thư viện phụ thuộc:

```bash
pip install -r requirements.txt
```

Hoặc cài thủ công:

```bash
pip install pygame numpy
```

### 2. Chạy game

```bash
python main.py
```

Menu sẽ hiện ra. Chọn:

- **Thuật toán**: Minimax hoặc Alpha-Beta Pruning
- **Độ sâu**: Từ 1 đến 6 (ảnh hưởng độ khó và tốc độ)
- **Bắt đầu**: Nhấn Enter hoặc click "BẮT ĐẦU"

### 3. Điều khiển game

| Phím/Nút | Tác dụng |
|----------|---------|
| **Click chuột** | Đặt quân X vào ô trống |
| **R** hoặc nút "Ván mới" | Reset game |
| **ESC** hoặc nút "Menu" | Quay lại menu |
| **Enter** | Bắt đầu game (từ menu) |
| **Mũi tên Trái/Phải** | Giảm/tăng độ sâu (từ menu) |

### 4. Luật chơi

- **Bàn cờ**: Lưới 9×9
- **Người chơi**: Bạn (X) vs AI (O)
- **Điều kiện thắng**: 4 quân liên tiếp (ngang, dọc hoặc chéo)
- **Hòa**: Khi bàn cờ đầy mà không có người thắng
- **Bạn đi trước**

---

## Giải thích thuật toán

### Minimax

Thuật toán tìm kiếm đệ quy, trong đó:

- **MAX node** (lượt AI): chọn nước đi có điểm cao nhất
- **MIN node** (lượt bạn): chọn nước đi có điểm thấp nhất

**Quá trình**:
1. Nếu độ sâu = 0 hoặc kết thúc game → trả về `evaluate(board)`
2. Nếu MAX → trả về `max(scores)` từ tất cả nước đi con
3. Nếu MIN → trả về `min(scores)` từ tất cả nước đi con

**Đánh đổi**: Duyệt toàn bộ; chậm nhưng đơn giản.

### Alpha-Beta Pruning

Tối ưu Minimax bằng cách **cắt tỉa các nhánh** không ảnh hưởng kết quả:

- Giữ `alpha` (MAX tốt nhất hiện tại) và `beta` (MIN tốt nhất hiện tại)
- Nếu `alpha >= beta` → **cắt tỉa** (bỏ qua các nước đi còn lại trong nhánh này)

**Kết quả**: Cùng nước đi như Minimax, nhưng **nhanh 10–100 lần** bằng cách khám phá ít node hơn.

### So sánh

| Tiêu chí | Minimax | Alpha-Beta |
|----------|---------|-----------|
| **Đúng đắn** | ✓ Tối ưu | ✓ Giống Minimax |
| **Tốc độ** | Chậm | Nhanh (ít node 10–100×) |
| **Độ sâu thực tiễn tối đa** | 3–4 | 5–6 |
| **Độ phức tạp** | Đơn giản | Phức tạp hơn |

---

## Hàm đánh giá

Heuristic đánh giá vị trí board bằng cách quét tất cả **cửa sổ 4 ô** theo 4 hướng (ngang, dọc, chéo):

1. Đếm quân liên tiếp của AI và của bạn
2. Nếu đối thủ có quân trong cửa sổ → điểm = 0 (bị chặn)
3. Ngược lại, cấp điểm dựa trên số quân liên tiếp:

```
4 quân liên tiếp:   100,000  (thắng ngay)
3 quân liên tiếp:    5,000   (AI) / 1,000 (Bạn—ưu tiên phòng thủ)
2 quân liên tiếp:      100
1 quân:               10
```

**Ý tưởng chính**: Phòng thủ được trọng số cao hơn để tránh thua trước khi thắng.

---

## Ghi chú về hiệu năng

### Threading

- **Tính toán AI** chạy trên thread daemon riêng
- **Giao diện Pygame** vẫn đáp ứng trong khi AI suy nghĩ
- **Kiểm tra kết quả** không chặn giao diện chính

### Tối ưu NumPy

- Board dùng `np.zeros((9, 9), dtype=np.int8)` để truy cập nhanh
- Truy cập mảng trực tiếp nhanh hơn tra cứu danh sách Python

### Clone board

- Board được clone trước khi truyền cho AI để tránh hỏng trạng thái
- Trạng thái board gốc không bao giờ thay đổi trong quá trình tìm kiếm

---

## Output console

Game in thống kê cho mỗi nước AI:

```
--- BẮT ĐẦU VÁN MỚI (Alpha-Beta - Depth: 3) ---

👉 AI đi ô: (4, 4)
   + Số nodes duyệt: 12,456
   + Thời gian: 45.32 ms
   + Điểm đánh giá: 2,500
------------------------------

==================================================
🏆 KẾT THÚC TRẬN ĐẤU
==================================================
Người chiến thắng: AI (O)

[TỔNG KẾT HIỆU NĂNG AI]
- Tổng số nodes đã duyệt  : 156,890
- Tổng thời gian suy nghĩ : 892.45 ms
==================================================
```

**Các chỉ số**:
- **Nodes duyệt**: Tổng nodes trong cây tìm kiếm
- **Thời gian**: Mili giây tường thực cho nước đi này
- **Điểm**: Đánh giá heuristic của nước đi cuối cùng

---

## Các mức độ khó

Chọn độ khó từ menu:

| Độ sâu | Tốc độ | Độ khó | Khuyến nghị |
|--------|--------|--------|-----------|
| 1 | Rất nhanh | Rất yếu | Học tập |
| 2 | Nhanh | Yếu | Bình thường |
| 3 | Vừa phải | Trung bình | **Được khuyến nghị** |
| 4 | Chậm | Mạnh | Thử thách |
| 5 | Rất chậm | Rất mạnh | Chuyên gia |
| 6 | Cực chậm | Siêu mạnh | Cần kiên nhẫn |

Độ sâu = độ sâu tìm kiếm (AI suy nghĩ bao nhiêu nước phía trước).

---

## Ghi chú phát triển

### Các quyết định thiết kế chính

1. **Module AI riêng**: Tất cả logic tìm kiếm và đánh giá ở thư mục `AI/` để dễ bảo trì
2. **Clone board an toàn**: Mỗi worker AI nhận một bản sao độc lập
3. **Đánh giá lười**: Chỉ quét cửa sổ một lần mỗi lần đánh giá board
4. **Phát hiện thắng sớm**: AI kiểm tra chiến thắng ngay trước khi tìm kiếm

### Quản lý trạng thái board

- `board.grid`: Mảng NumPy 9×9 (0 = trống, 1 = người, 2 = AI)
- `game_state.history`: Danh sách tuple `(hàng, cột, người_chơi)`
- `board._winner`, `board._winning_cells`: Được đặt sau `check_win()`

### Cấu trúc giao diện Pygame

- `BoardRenderer.render()` được gọi mỗi frame
- Sidebar hiển thị thống kê AI hiện tại (nodes, thời gian, điểm)
- Nút bấm là những kiểm tra va chạm `pygame.Rect` đơn giản

---

## Yêu cầu

- **Python** >= 3.8
- **pygame** — Giao diện và game loop
- **numpy** — Các phép toán board hiệu quả

---

## Tags

#caro #gomoku #minimax #alphabeta #pygame #python #game-ai
