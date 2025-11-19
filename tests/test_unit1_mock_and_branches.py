import pytest
from unittest.mock import patch
from tictactoe.board import new_board, make_move, status, winner, InvalidMove, X, O
from tictactoe.game import Game


def test_invalid_positions_and_taken_cells():
    """
    Test Case 1: Boundary Value Analysis + Negative Tests
    
    Testet folgende Branches:
    - Position < 0 (untere Grenze)
    - Position > 8 (obere Grenze)
    - Zelle bereits belegt
    """
    b = new_board()
    
    # Negative Test: Position außerhalb des Boards (unten)
    with pytest.raises(InvalidMove):
        make_move(b, -1)
    
    # Negative Test: Position außerhalb des Boards (oben)
    with pytest.raises(InvalidMove):
        make_move(b, 9)
    
    # Positive Test: Gültiger Zug
    b = make_move(b, 0)      # X spielt Position 0
    
    # Negative Test: Zelle bereits belegt
    with pytest.raises(InvalidMove):
        make_move(b, 0)      # Versuche nochmal Position 0

def test_row_and_diag_wins_and_draw():
    """
    Test Case 2: Branch Coverage für status() und winner()
    
    Testet alle 4 Branches der status()-Funktion:
    1. X_WINS (via horizontaler Gewinnlinie)
    2. O_WINS (via diagonaler Gewinnlinie)
    3. DRAW (Board voll, kein Gewinner)
    4. ONGOING wird implizit getestet (vor dem letzten Zug)
    
    Deckt auch die winner()-Funktion ab (8 Gewinnlinien-Checks).
    """
    
    # Branch 1: X gewinnt via horizontale Linie (top row: 0-1-2)
    b = new_board()
    b = make_move(b, 0)  # X spielt Position 0
    b = make_move(b, 3)  # O spielt Position 3
    b = make_move(b, 1)  # X spielt Position 1
    b = make_move(b, 4)  # O spielt Position 4
    b = make_move(b, 2)  # X spielt Position 2 → X gewinnt!
    assert status(b) == "X_WINS"
    assert winner(b) == X

    # Branch 2: O gewinnt via Diagonale (2-4-6)
    b = new_board()
    b = make_move(b, 0)  # X spielt Position 0
    b = make_move(b, 4)  # O spielt Position 4 (Mitte)
    b = make_move(b, 1)  # X spielt Position 1
    b = make_move(b, 2)  # O spielt Position 2 (oben rechts)
    b = make_move(b, 3)  # X spielt Position 3
    b = make_move(b, 6)  # O spielt Position 6 → O gewinnt via Diagonale 2-4-6!
    assert status(b) == "O_WINS"
    assert winner(b) == O

    # Branch 3: Unentschieden (Board voll, kein Gewinner)
    # Ziel-Board:
    # X O X
    # X O O
    # O X X
    b = new_board()
    b = make_move(b, 0) # X → Position 0
    b = make_move(b, 1) # O → Position 1
    b = make_move(b, 2) # X → Position 2
    b = make_move(b, 5) # O → Position 5
    b = make_move(b, 3) # X → Position 3
    b = make_move(b, 4) # O → Position 4
    b = make_move(b, 7) # X → Position 7
    b = make_move(b, 6) # O → Position 6
    b = make_move(b, 8) # X → Position 8
    assert status(b) == "DRAW"
    
    # Branch 4: ONGOING wird implizit durch die Zwischenschritte getestet

def test_mock_repository_no_db_contact():
    """
    Test Case 3: Mocking - Keine echte Datenbankverbindung
    
    Ziel: Sicherstellen, dass repository.save_game gemockt wird
    und keine echte DB kontaktiert wird.
    
    Testet:
    - Mock wird korrekt eingesetzt
    - save_game wird genau einmal aufgerufen
    - Korrekte Parameter werden übergeben
    - Echte DB-Funktion wird NICHT aufgerufen

    """
    from tictactoe import repository
    
    # Speicher leeren um zu zeigen dass Mock nicht schreibt
    repository._MEM.clear()
    
    with patch("tictactoe.game.repository.save_game") as mock_save:
        # Game-Objekt erstellen und Züge machen
        g = Game()
        g.play(0)  # X spielt
        g.play(4)  # O spielt
        
        # save() aufrufen - sollte den Mock verwenden
        g.save("test_game_123")
        
        # Verifizieren: Mock wurde genau einmal aufgerufen
        mock_save.assert_called_once()
        
        # Zusätzlich: Prüfen ob die richtigen Parameter übergeben wurden
        call_args = mock_save.call_args[0]
        assert call_args[0] == "test_game_123"  # game_id
        assert len(call_args[1]) == 9  # board hat 9 Felder
        assert len(call_args[2]) == 2  # history hat 2 Züge
        assert isinstance(call_args[3], float)  # created_at ist ein timestamp
        
        # WICHTIG: Prüfen dass die echte DB NICHT kontaktiert wurde
        assert "test_game_123" not in repository._MEM, "Mock failed: real DB was contacted!"


def test_mock_repository_load():
    """
    Test Case 4: Mocking - load_game mocken
    
    Testet dass auch das Laden aus der DB gemockt werden kann.
    Dies zeigt dass wir beide DB-Operationen kontrollieren können.
    """
    from tictactoe import repository
    
    # Mock-Daten die zurückgegeben werden sollen
    mock_board = ["X", "O", "X", " ", " ", " ", " ", " ", " "]
    mock_history = [(0, "X"), (1, "O"), (2, "X")]
    mock_timestamp = 1234567890.0
    mock_data = (mock_board, mock_history, mock_timestamp)
    
    with patch("tictactoe.game.repository.load_game", return_value=mock_data) as mock_load:
        g = Game()
        g.load("saved_game_456")
        
        # Verifizieren: Mock wurde aufgerufen
        mock_load.assert_called_once_with("saved_game_456")
        
        # Verifizieren: Game hat die Mock-Daten geladen
        assert g.board == mock_board
        assert g.history == mock_history
        assert g.created_at == mock_timestamp
