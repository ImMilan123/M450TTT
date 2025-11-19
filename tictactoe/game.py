
import time
from typing import List, Tuple, Optional
from .board import new_board, make_move, status, winner
from . import repository

class Game:
    def __init__(self):
        self.board = new_board()
        self.history: List[Tuple[int, str]] = []
        self.created_at = time.time()

    def play(self, pos: int) -> None:
        before = self.board
        after = make_move(before, pos)
        moved_player = "?"
        for i,(b,a) in enumerate(zip(before, after)):
            if b != a:
                moved_player = a
                break
        self.board = after
        self.history.append((pos, moved_player))

    def save(self, game_id: str) -> None:
        repository.save_game(game_id, self.board, self.history, self.created_at)

    def load(self, game_id: str) -> None:
        data = repository.load_game(game_id)
        self.board, self.history, self.created_at = data

    def state(self) -> str:
        return status(self.board)

    def winner(self) -> Optional[str]:
        return winner(self.board)
