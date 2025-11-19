
from typing import List, Optional, Tuple

EMPTY = " "
X = "X"
O = "O"

class InvalidMove(Exception):
    pass

def new_board() -> List[str]:
    return [EMPTY] * 9

def is_valid_pos(pos: int) -> bool:
    return 0 <= pos <= 8

def current_player(board: List[str]) -> str:
    x_count = board.count(X)
    o_count = board.count(O)
    return X if x_count == o_count else O

def make_move(board: List[str], pos: int) -> List[str]:
    if not is_valid_pos(pos):
        raise InvalidMove("Position out of range")
    if board[pos] != EMPTY:
        raise InvalidMove("Cell already taken")
    if winner(board) is not None or is_full(board):
        raise InvalidMove("Game is already over")
    newb = board.copy()
    newb[pos] = current_player(board)
    return newb

def is_full(board: List[str]) -> bool:
    return all(cell != EMPTY for cell in board)

def winner(board: List[str]) -> Optional[str]:
    lines = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def status(board: List[str]) -> str:
    w = winner(board)
    if w == X:
        return "X_WINS"
    elif w == O:
        return "O_WINS"
    elif is_full(board):
        return "DRAW"
    else:
        return "ONGOING"

# --- TDD Feature: undo last move ---
def undo_move(board: List[str], history: List[Tuple[int, str]]) -> List[str]:
    if not history:
        raise InvalidMove("No moves to undo")
    last_pos, last_player = history[-1]
    if not is_valid_pos(last_pos):
        raise InvalidMove("Invalid history position")
    if board[last_pos] != last_player:
        raise InvalidMove("History inconsistent with board")
    newb = board.copy()
    newb[last_pos] = EMPTY
    return newb
