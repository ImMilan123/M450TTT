#!/usr/bin/env bash
#
# Mutation Testing Script für M450 LB1
# 
# Dieses Script führt Mutation Testing mit mutmut aus.
# Mutation Testing testet die Qualität der Tests, nicht nur den Code.
#
# Verwendung:
#   ./run_mutation_tests.sh
#
# Voraussetzungen:
#   pip install mutmut pytest
#

set -euo pipefail

echo "========================================"
echo "MUTATION TESTING - M450 LB1"
echo "========================================"
echo ""
echo "Was ist Mutation Testing?"
echo "- Mutmut ändert automatisch den Code (z.B. == zu !=)"
echo "- Tests werden gegen diese Mutanten laufen gelassen"
echo "- Wenn Tests fehlschlagen = Mutant getötet = guter Test!"
echo "- Mutation Score = Getötete Mutanten / Alle Mutanten"
echo ""
echo "Ziel: >80% Mutation Score"
echo "========================================"
echo ""

# Check if mutmut is installed
if ! command -v mutmut &> /dev/null; then
    echo "❌ ERROR: mutmut is not installed"
    echo ""
    echo "Install with:"
    echo "  pip install mutmut"
    echo ""
    exit 1
fi

# Check if pytest is installed
if ! python3 -c "import pytest" 2>/dev/null; then
    echo "❌ ERROR: pytest is not installed"
    echo ""
    echo "Install with:"
    echo "  pip install pytest"
    echo ""
    exit 1
fi

echo "✓ Dependencies OK (mutmut, pytest)"
echo ""

# Clean previous mutation testing cache
if [ -f .mutmut-cache ]; then
    echo "Cleaning previous mutation cache..."
    rm -f .mutmut-cache
    echo "✓ Cache cleaned"
    echo ""
fi

echo "Starting mutation testing..."
echo "Target: tictactoe/board.py"
echo "This will take 1-3 minutes..."
echo ""
echo "========================================"
echo ""

# Run mutmut
# --paths-to-mutate: Only mutate board.py (core logic)
# --runner: Use pytest to run tests
mutmut run --paths-to-mutate=tictactoe/board.py --runner="pytest -x -q --tb=no" || true

echo ""
echo "========================================"
echo "RESULTS"
echo "========================================"
echo ""

# Show summary
echo "Mutation Score Summary:"
echo ""
mutmut results || echo "(Results command may have issues on Python 3.13+, but data is above)"

echo ""
echo "Legend:"
echo "  🎉 = Killed (test caught the mutation) ← GOOD!"
echo "  🤔 = Suspicious (test might be flaky)"
echo "  🙁 = Survived (mutation not caught) ← Tests have gaps"
echo "  ⏰ = Timeout"
echo "  🔇 = Skipped"
echo ""
echo "========================================"
echo ""
echo "To see details of specific mutants:"
echo "  mutmut show <ID>"
echo ""
echo "Example: mutmut show 1"
echo ""

