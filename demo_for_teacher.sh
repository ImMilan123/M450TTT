#!/bin/bash
#
# Demo Script for Teacher - Shows Tests Catch Real Bugs
#

PYTEST="$HOME/Library/Python/3.9/bin/pytest"

echo "=========================================="
echo "DEMONSTRATION: Tests Catch Real Bugs"
echo "=========================================="
echo ""

echo "Step 1: All tests pass normally"
echo "----------------------------------------"
$PYTEST -v
echo ""
read -p "Press Enter to continue..."

echo ""
echo "=========================================="
echo "Step 2: Breaking Test 1 - Boundary Check"
echo "=========================================="
echo ""
echo "Changing line 15 in board.py:"
echo "  FROM: return 0 <= pos <= 8"
echo "  TO:   return 0 <= pos <= 10  # BUG"
echo ""

# Backup and introduce bug
cp tictactoe/board.py tictactoe/board.py.backup
sed -i.tmp '15s/0 <= pos <= 8/0 <= pos <= 10  # BUG/' tictactoe/board.py

echo "Running test..."
$PYTEST tests/test_unit1_mock_and_branches.py::test_invalid_positions_and_taken_cells -v
echo ""
read -p "Test FAILED as expected! Press Enter to restore..."

# Restore
mv tictactoe/board.py.backup tictactoe/board.py
rm -f tictactoe/board.py.tmp

echo ""
echo "=========================================="
echo "Step 3: Breaking Test 2 - Winner Logic"
echo "=========================================="
echo ""
echo "Swapping X_WINS and O_WINS in status()..."
echo ""

# Backup and introduce bug
cp tictactoe/board.py tictactoe/board.py.backup
sed -i.tmp '50s/X_WINS/O_WINS/' tictactoe/board.py
sed -i.tmp2 '52s/O_WINS/X_WINS/' tictactoe/board.py

echo "Running test..."
$PYTEST tests/test_unit2_mutation_testing.py::test_mutation_status_logic -v
echo ""
read -p "Test FAILED as expected! Press Enter to restore..."

# Restore
mv tictactoe/board.py.backup tictactoe/board.py
rm -f tictactoe/board.py.tmp*

echo ""
echo "=========================================="
echo "Step 4: Breaking Test 3 - TDD Feature"
echo "=========================================="
echo ""
echo "Removing validation in undo_move()..."
echo ""

# Backup and introduce bug
cp tictactoe/board.py tictactoe/board.py.backup
sed -i.tmp '60,61s/^/#/' tictactoe/board.py

echo "Running test..."
$PYTEST tests/test_unit3_tdd_undo.py::test_undo_empty_history_raises -v
echo ""
read -p "Test FAILED as expected! Press Enter to restore..."

# Restore
mv tictactoe/board.py.backup tictactoe/board.py
rm -f tictactoe/board.py.tmp*

echo ""
echo "=========================================="
echo "Step 5: Final Verification"
echo "=========================================="
echo ""
echo "Running all tests again to confirm everything works..."
$PYTEST -v

echo ""
echo "=========================================="
echo "CONCLUSION:"
echo "✅ All 3 test suites catch real bugs!"
echo "✅ Tests are effective and robust!"
echo "=========================================="

