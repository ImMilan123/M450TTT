
# Simulated repository that would hit a database.
from typing import List, Tuple

_MEM = {}

def save_game(game_id: str, board: list, history: list, created_at: float) -> None:
    _MEM[game_id] = (board, history, created_at)

def load_game(game_id: str):
    return _MEM.get(game_id, ([" "]*9, [], 0.0))
