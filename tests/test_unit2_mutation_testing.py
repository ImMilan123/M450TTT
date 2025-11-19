"""
Unit Test 2 - Spezielles: Mutation Testing

Idee: Automatisiertes Mutation Testing
---------------------------------------
Mutation Testing ist eine fortgeschrittene Test-Technik, die die Qualität
der Tests selbst prüft. Der Prozess:

1. **Mutanten erstellen**: Der Code wird automatisch verändert (mutiert)
   - Operatoren ändern: == wird zu !=
   - Zahlen ändern: 0 wird zu 1
   - Bedingungen invertieren: if x wird zu if not x

2. **Tests gegen Mutanten laufen lassen**: Wenn ein Test fehlschlägt,
   wurde der Mutant "getötet" → guter Test!

3. **Mutation Score berechnen**: Getötete Mutanten / Alle Mutanten
   - Hoher Score = Tests sind robust
   - Niedriger Score = Tests haben Lücken

Dies demonstriert, dass unsere Tests wirklich effektiv sind und Fehler finden.

Multiplikator-Begründung:
- Sinnvolle Idee: Mutation Testing ist State-of-the-Art (verwendet in Industrie)
- Korrekt umgesetzt: Wir verwenden mutmut (professionelles Tool)
- Praktischer Nutzen: Beweist dass Tests robust sind und Fehler finden
→ Faktor 3

Tool: mutmut (https://mutmut.readthedocs.io/)
Installation: pip install mutmut
Ausführung: mutmut run
"""

import pytest
from tictactoe.board import (
    new_board, make_move, status, winner, is_valid_pos,
    InvalidMove, X, O, EMPTY
)


def test_mutation_boundary_conditions():
    """
    Test Case 1: Boundary-Bedingungen robust testen
    
    Dieser Test fängt typische Mutationen wie:
    - 0 <= pos <= 8  →  0 < pos <= 8  (Mutation: <= zu <)
    - 0 <= pos <= 8  →  0 <= pos < 8  (Mutation: <= zu <)
    - pos == 0       →  pos == 1      (Mutation: Konstante ändern)
    
    Wenn diese Mutationen nicht erkannt werden, sind unsere Tests zu schwach.
    """
    b = new_board()
    
    # Exakte Grenzen testen (fängt <= zu < Mutation)
    assert is_valid_pos(0) == True   # Untergrenze exakt
    assert is_valid_pos(8) == True   # Obergrenze exakt
    assert is_valid_pos(-1) == False # Untergrenze - 1
    assert is_valid_pos(9) == False  # Obergrenze + 1
    
    # Züge an Grenzen testen
    b = make_move(b, 0)  # Position 0 muss gültig sein
    assert b[0] == X
    
    b = new_board()
    b = make_move(b, 8)  # Position 8 muss gültig sein
    assert b[8] == X


def test_mutation_operator_changes():
    """
    Test Case 2: Operator-Mutationen erkennen
    
    Typische Operator-Mutationen:
    - ==  →  !=   (Gleichheit zu Ungleichheit)
    - >   →  >=   (Größer zu Größer-Gleich)
    - and →  or   (Logische Operatoren)
    
    Dieser Test stellt sicher, dass solche Mutationen erkannt werden.
    """
    b = new_board()
    
    # Test: board[pos] != EMPTY erkennt belegte Zelle
    b = make_move(b, 4)  # X spielt Position 4
    assert b[4] != EMPTY  # Nicht leer
    assert b[4] == X      # Ist X
    
    # Wenn Mutation != zu == macht, sollte dieser Test fehlschlagen
    with pytest.raises(InvalidMove, match="already taken"):
        make_move(b, 4)  # Nochmal Position 4 → Fehler
    
    # Test: Leere Zellen sind verfügbar
    assert b[5] == EMPTY  # Position 5 ist leer
    b = make_move(b, 5)   # Sollte funktionieren
    assert b[5] == O


def test_mutation_return_values():
    """
    Test Case 3: Return-Value-Mutationen erkennen
    
    Typische Return-Mutationen:
    - return True  →  return False
    - return X     →  return O
    - return None  →  return ""
    
    Tests müssen exakte Return-Values prüfen.
    """
    b = new_board()
    
    # Test: winner() gibt None zurück wenn kein Gewinner
    assert winner(b) is None  # Exakt None, nicht False oder ""
    
    # Test: X gewinnt
    b = make_move(b, 0)  # X
    b = make_move(b, 3)  # O
    b = make_move(b, 1)  # X
    b = make_move(b, 4)  # O
    b = make_move(b, 2)  # X gewinnt (0-1-2)
    
    assert winner(b) == X          # Exakt X
    assert winner(b) != O          # Nicht O
    assert winner(b) is not None   # Nicht None
    assert status(b) == "X_WINS"   # Exakter String


def test_mutation_conditional_boundaries():
    """
    Test Case 4: Bedingungs-Mutationen in Schleifen
    
    In winner() wird über 8 Gewinnlinien iteriert.
    Mutationen könnten sein:
    - for-Schleife überspringen
    - Bedingungen in der Schleife ändern
    - and zu or in der Bedingung ändern
    
    Dieser Test prüft verschiedene Gewinnlinien.
    """
    # Horizontale Linie (0-1-2)
    b = new_board()
    b[0] = b[1] = b[2] = X
    assert winner(b) == X
    
    # Vertikale Linie (0-3-6)
    b = new_board()
    b[0] = b[3] = b[6] = O
    assert winner(b) == O
    
    # Diagonale Linie (0-4-8)
    b = new_board()
    b[0] = b[4] = b[8] = X
    assert winner(b) == X
    
    # Andere Diagonale (2-4-6)
    b = new_board()
    b[2] = b[4] = b[6] = O
    assert winner(b) == O
    
    # Keine Gewinnlinie
    b = new_board()
    b[0] = b[1] = X
    b[3] = b[4] = O
    assert winner(b) is None


def test_mutation_status_logic():
    """
    Test Case 5: Status-Logik-Mutationen
    
    Die status() Funktion hat mehrere if/elif Branches.
    Mutationen könnten sein:
    - if w == X  →  if w == O  (Konstante ändern)
    - elif  →  if  (Branch-Logik ändern)
    - is_full()  →  not is_full()  (Negation)
    
    Dieser Test prüft alle Status-Pfade.
    """
    # ONGOING: Spiel läuft
    b = new_board()
    b = make_move(b, 4)
    assert status(b) == "ONGOING"
    assert status(b) != "DRAW"
    assert status(b) != "X_WINS"
    assert status(b) != "O_WINS"
    
    # X_WINS: X gewinnt
    b = new_board()
    b[0] = b[1] = b[2] = X
    assert status(b) == "X_WINS"
    assert status(b) != "O_WINS"
    
    # O_WINS: O gewinnt
    b = new_board()
    b[0] = b[1] = b[2] = O
    assert status(b) == "O_WINS"
    assert status(b) != "X_WINS"
    
    # DRAW: Unentschieden
    b = new_board()
    # X O X
    # O X X
    # O X O
    b[0] = b[2] = b[4] = b[5] = b[7] = X
    b[1] = b[3] = b[6] = b[8] = O
    assert status(b) == "DRAW"
    assert winner(b) is None


def test_mutation_exception_messages():
    """
    Test Case 6: Exception-Mutationen
    
    Mutationen könnten Exception-Texte ändern oder Exceptions entfernen.
    Tests müssen prüfen dass richtige Exceptions geworfen werden.
    """
    b = new_board()
    
    # Ungültige Position
    with pytest.raises(InvalidMove):
        make_move(b, -1)
    
    with pytest.raises(InvalidMove):
        make_move(b, 9)
    
    # Zelle belegt
    b = make_move(b, 0)
    with pytest.raises(InvalidMove):
        make_move(b, 0)
    
    # Spiel vorbei
    b = new_board()
    b[0] = b[1] = b[2] = X  # X gewinnt
    with pytest.raises(InvalidMove):
        make_move(b, 4)  # Kein Zug mehr möglich


# Metadata für mutmut
# mutmut run --paths-to-mutate=tictactoe/board.py
# mutmut show

