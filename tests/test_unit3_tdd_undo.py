"""
Unit Test 3 - TDD (Test-Driven Development)

Feature: undo_move() - Letzten Zug rückgängig machen
----------------------------------------------------

TDD-Prozess:
1. Design: Feature spezifiziert (siehe Teil 3a unten)
2. Tests geschrieben (dieser File) - Tests schlagen fehl (RED)
3. Implementierung (board.py Zeilen 59-69) - Tests laufen durch (GREEN)
4. Refactoring (optional)

Teil 3a - Design:
-----------------
Feature: undo_move(board, history) -> board
- Entfernt den letzten Zug vom Board
- Benötigt history = [(pos, player), ...] um zu wissen, welches Feld geleert werden soll
- Wirft InvalidMove wenn:
  * History leer ist (kein Zug zum Rückgängigmachen)
  * History inkonsistent ist (letzter Zug passt nicht zum Board)
  * Position ungültig ist

Komplexität:
- 4 Branches (empty history, invalid pos, inconsistent, success)
→ Multiplikator: Faktor 2

Teil 3b - Implementierung:
--------------------------
Nach dem Schreiben der Tests wurde undo_move() implementiert.
Alle Tests laufen erfolgreich durch.
"""

import pytest
from tictactoe.board import new_board, make_move, undo_move, InvalidMove


def test_undo_last_move_ok():
    """
    Test Case 1: Erfolgreicher Undo (Happy Path)
    
    Testet, dass der letzte Zug korrekt rückgängig gemacht wird:
    - Position wird geleert
    - Restliches Board bleibt intakt
    """
    b = new_board()
    b = make_move(b, 0)  # X spielt Position 0
    b = make_move(b, 4)  # O spielt Position 4
    history = [(0, "X"), (4, "O")]
    
    # Undo: Letzten Zug (O bei Position 4) rückgängig machen
    b2 = undo_move(b, history)
    
    assert b2[4] == " "   # Position 4 sollte jetzt leer sein
    assert b2[0] == "X"   # Position 0 sollte noch X haben

def test_undo_empty_history_raises():
    """
    Test Case 2: Fehlerfall - Leere History
    
    Testet, dass InvalidMove geworfen wird, wenn keine Züge
    zum Rückgängigmachen vorhanden sind.
    """
    b = new_board()
    with pytest.raises(InvalidMove, match="No moves to undo"):
        undo_move(b, [])

def test_undo_history_inconsistent():
    """
    Test Case 3: Fehlerfall - Inkonsistente History
    
    Testet, dass InvalidMove geworfen wird, wenn die History
    nicht zum aktuellen Board-Status passt.
    
    Szenario: Board hat X bei Position 0, aber History sagt O.
    Dies deutet auf einen Fehler hin (z.B. korrupte Daten).
    """
    b = new_board()
    b = make_move(b, 0)  # X spielt Position 0
    
    # History behauptet fälschlicherweise, dass O bei Position 0 ist
    with pytest.raises(InvalidMove, match="History inconsistent"):
        undo_move(b, [(0, "O")])
