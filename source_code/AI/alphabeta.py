from board import Board
from constants import AI, HUMAN, SCORE_WIN
from AI.evaluator import Evaluator

class AlphaBetaAI:
    def __init__(self, evaluator: Evaluator, depth: int = 3):
        self.evaluator     = evaluator
        self.depth         = depth
        self.nodes_visited = 0

    def get_best_move(self, board: Board) -> tuple[tuple[int, int], int]:
        self.nodes_visited = 0
        best_score = -10 ** 9
        best_move  = None
        alpha      = -10 ** 9
        beta       =  10 ** 9

        for (r, c) in board.valid_moves():
            board.set(r, c, AI)
            if board.check_win(r, c, AI):
                board.set(r, c, 0)
                board._winner = None
                board._winning_cells = []
                return ((r, c), SCORE_WIN)
            
            score = self._alphabeta(board, self.depth - 1, alpha, beta, False, r, c)
            
            board.set(r, c, 0)
            board._winner = None
            board._winning_cells = []
            
            if score > best_score:
                best_score = score
                best_move  = (r, c)
            alpha = max(alpha, best_score)

        return (best_move, best_score)

    def _alphabeta(self, board: Board, depth: int,
                   alpha: int, beta: int,
                   is_max: bool, last_r: int, last_c: int) -> int:
        self.nodes_visited += 1
        last_player = AI if not is_max else HUMAN

        if board.check_win(last_r, last_c, last_player):
            board._winner = None
            board._winning_cells = []
            return SCORE_WIN if last_player == AI else -SCORE_WIN

        if depth == 0 or board.is_full():
            return self.evaluator.evaluate(board)

        moves = board.valid_moves()
        board._winner = None
        board._winning_cells = []

        if is_max:
            best = -10 ** 9
            player = AI
            for r, c in moves:
                board.set(r, c, player)
                val = self._alphabeta(board, depth - 1, alpha, beta, False, r, c)
                board.set(r, c, 0)
                board._winner = None
                board._winning_cells = []
                best  = max(best, val)
                alpha = max(alpha, best)
                if alpha >= beta:
                    break
            return best
        else:
            best = 10 ** 9
            player = HUMAN
            for r, c in moves:
                board.set(r, c, player)
                val = self._alphabeta(board, depth - 1, alpha, beta, True, r, c)
                board.set(r, c, 0)
                board._winner = None
                board._winning_cells = []
                best = min(best, val)
                beta = min(beta, best)
                if alpha >= beta:
                    break
            return best