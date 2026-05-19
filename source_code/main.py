import sys
import threading
import pygame
import time
from game_state import GameState
from constants  import (
    WINDOW_W, WINDOW_H, MENU_W, MENU_H, FPS,
    ALGO_MINIMAX, ALGO_ALPHABETA, HUMAN, AI,
)
from AI.evaluator  import Evaluator
from AI.minimax    import MinimaxAI
from AI.alphabeta  import AlphaBetaAI
from UI.menu           import MenuScreen
from UI.board_renderer import BoardRenderer, BTN_UNDO, BTN_RESTART, BTN_MENU

pygame.init()
pygame.display.set_caption("Gomoku 4-in-a-row - AI Statistics")

def make_ai(algo: str, depth: int, evaluator: Evaluator):
    if algo == ALGO_MINIMAX:
        return MinimaxAI(evaluator, depth)
    else:
        return AlphaBetaAI(evaluator, depth)

def run_menu() -> tuple | None:
    screen = pygame.display.set_mode((MENU_W, MENU_H))
    menu   = MenuScreen(screen)
    return menu.run()

def run_game(algo: str, depth: int) -> str:
    screen   = pygame.display.set_mode((WINDOW_W, WINDOW_H))
    renderer = BoardRenderer(screen)
    clock    = pygame.time.Clock()

    evaluator = Evaluator()
    ai        = make_ai(algo, depth, evaluator)

    gs           = GameState()
    ai_thinking  = False
    
    # Biến lưu trữ thống kê AI cho lượt hiện tại (để hiển thị lên UI)
    ai_nodes     = 0
    ai_score     = 0
    ai_time      = 0.0
    ai_move_ready: list = []

    # Biến lưu trữ thống kê TỔNG cho toàn bộ ván đấu
    total_ai_nodes = 0
    total_ai_time  = 0.0
    printed_final_stats = False 

    def ai_worker(board_copy):
        start_t = time.perf_counter()
        move, score = ai.get_best_move(board_copy)
        duration = (time.perf_counter() - start_t) * 1000
        ai_move_ready.append((move, score, ai.nodes_visited, duration))

    print(f"\n--- BẮT ĐẦU VÁN MỚI ({algo} - Depth: {depth}) ---")

    while True:
        dt = clock.tick(FPS)
        
        # 1. Logic AI
        if not gs.is_over and gs.current == AI and not ai_thinking:
            ai_thinking = True
            threading.Thread(target=ai_worker, args=(gs.board.clone(),), daemon=True).start()

        # Xử lý khi AI vừa tính toán xong MỘT NƯỚC ĐI
        if ai_thinking and ai_move_ready:
            move, score, nodes, duration = ai_move_ready.pop()
            
            ai_nodes = nodes
            ai_score = score
            ai_time  = duration
            
            if move:
                r, c = move
                # Cộng dồn vào tổng số liệu cả ván
                total_ai_nodes += nodes
                total_ai_time  += duration
                
                # --- IN THÔNG TIN TỪNG NƯỚC ĐI RA CONSOLE ---
                print(f"👉 AI đi ô: ({r}, {c})")
                print(f"   + Số nodes duyệt: {nodes:,}")
                print(f"   + Thời gian: {duration:.2f} ms")
                print(f"   + Điểm đánh giá: {score}")
                print("-" * 30)
                
                gs.place(r, c)
            ai_thinking = False

        # --- KIỂM TRA VÀ IN KẾT QUẢ CUỐI CÙNG KHI KẾT THÚC VÁN ---
        if gs.is_over and not printed_final_stats:
            print("\n" + "="*50)
            print("🏆 KẾT THÚC TRẬN ĐẤU")
            print("="*50)
            
            if gs.state == gs.STATE_WIN:
                winner_name = "BẠN (X)" if gs.winner == HUMAN else "AI (O)"
                print(f"Người chiến thắng: {winner_name}")
            else:
                print("Kết quả: HÒA")
                
            print("\nTrạng thái bàn cờ cuối cùng:")
            print(gs.board) 
            
            print(f"\n[TỔNG KẾT HIỆU NĂNG AI]")
            print(f"- Tổng số nodes đã duyệt  : {total_ai_nodes:,}")
            print(f"- Tổng thời gian suy nghĩ : {total_ai_time:.2f} ms")
            print("="*50 + "\n")
            
            printed_final_stats = True

        # 2. Xử lý sự kiện người dùng
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                elif event.key == pygame.K_r:
                    # Reset game và các thông số thống kê
                    gs.reset(); ai_thinking = False; ai_move_ready.clear()
                    ai_nodes = 0; ai_score = 0; ai_time = 0.0
                    total_ai_nodes = 0; total_ai_time = 0.0; printed_final_stats = False
                    print("\n--- ĐÃ RESET VÁN MỚI ---")

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                btn = renderer.get_button_at(pos)
                if btn == BTN_RESTART:
                    gs.reset(); ai_thinking = False; ai_move_ready.clear()
                    ai_nodes = 0; ai_score = 0; ai_time = 0.0
                    total_ai_nodes = 0; total_ai_time = 0.0; printed_final_stats = False
                    print("\n--- ĐÃ RESET VÁN MỚI ---")
                    continue
                elif btn == BTN_MENU:
                    return "menu"

                if (not gs.is_over and gs.current == HUMAN and not ai_thinking):
                    cell = BoardRenderer.px_to_cell(*pos)
                    if cell and gs.board.is_empty(*cell):
                        gs.place(*cell)

        # 3. Cập nhật giao diện Pygame
        renderer.render(gs, algo, depth, ai_thinking, ai_nodes, ai_score, ai_time)

def main():
    while True:
        result = run_menu()
        if result is None:
            break
        algo, depth = result
        outcome = run_game(algo, depth)
        if outcome == "quit":
            break

if __name__ == "__main__":
    main()