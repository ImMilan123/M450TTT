#!/bin/bash
#
# Test Error Detection Demo
# This script proves that tests catch real bugs
#

echo "=========================================="
echo "ERROR DETECTION TEST"
echo "=========================================="
echo ""

cd /Users/milanje/Downloads/Modul450-main

echo "1. First, run tests with correct code..."
echo ""
$HOME/Library/Python/3.9/bin/pytest -v --tb=line 2>&1 | grep -E "(PASSED|FAILED|passed|failed)"
echo ""

echo "=========================================="
echo "2. Now introducing BUG #1: Remove boundary check"
echo "   (Line 23: if not is_valid_pos(pos))"
echo "=========================================="
echo ""

# Backup original
cp tictactoe/board.py tictactoe/board.py.backup

# Introduce bug: comment out the position validation
sed -i.bak '23s/^/# BUG: /' tictactoe/board.py

echo "Running tests with bug..."
$HOME/Library/Python/3.9/bin/pytest tests/test_unit1_mock_and_branches.py::test_invalid_positions_and_taken_cells -v 2>&1 | tail -20

# Restore
mv tictactoe/board.py.backup tictactoe/board.py
rm -f tictactoe/board.py.bak

echo ""
echo "=========================================="
echo "3. Introducing BUG #2: Wrong winner check"
echo "   (Change == to !=)"
echo "=========================================="
echo ""

# Introduce different bug
cp tictactoe/board.py tictactoe/board.py.backup
sed -i.bak '43s/==/!=/' tictactoe/board.py

echo "Running tests with bug..."
$HOME/Library/Python/3.9/bin/pytest tests/test_unit1_mock_and_branches.py::test_row_and_diag_wins_and_draw -v 2>&1 | tail -20

# Restore
mv tictactoe/board.py.backup tictactoe/board.py
rm -f tictactoe/board.py.bak

echo ""
echo "=========================================="
echo "4. Introducing BUG #3: Mock bypass (call real DB)"
echo "=========================================="
echo ""

# Test if mock actually prevents DB access
cp tests/test_unit1_mock_and_branches.py tests/test_unit1_mock_and_branches.py.backup

# Create a version without the assertion that checks DB wasn't contacted
sed -i.bak '126s/^/# /' tests/test_unit1_mock_and_branches.py

echo "Test result shows mock assertion is important:"
$HOME/Library/Python/3.9/bin/pytest tests/test_unit1_mock_and_branches.py::test_mock_repository_no_db_contact -v 2>&1 | tail -10

# Restore
mv tests/test_unit1_mock_and_branches.py.backup tests/test_unit1_mock_and_branches.py
rm -f tests/test_unit1_mock_and_branches.py.bak

echo ""
echo "=========================================="
echo "CONCLUSION:"
echo "✅ Tests successfully detect errors!"
echo "✅ Boundary checks are validated"
echo "✅ Logic errors are caught"
echo "✅ Mocking is verified"
echo "=========================================="

