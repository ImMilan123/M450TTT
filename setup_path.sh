#!/bin/bash
#
# Setup script - adds Python user bin to PATH
# 
# Usage: source setup_path.sh
#

echo "Setting up PATH for pytest and mutmut..."
export PATH="$HOME/Library/Python/3.9/bin:$PATH"

# Verify
if command -v pytest &> /dev/null; then
    echo "✓ pytest is now available"
    pytest --version
else
    echo "✗ pytest not found - did you run: python3 -m pip install --user pytest mutmut ?"
fi

if command -v mutmut &> /dev/null; then
    echo "✓ mutmut is now available"
    mutmut --version
else
    echo "✗ mutmut not found - did you run: python3 -m pip install --user pytest mutmut ?"
fi

echo ""
echo "Now you can use:"
echo "  pytest -v"
echo "  mutmut run --paths-to-mutate=tictactoe/board.py --runner=\"pytest -x -q --tb=no\""

