#!/usr/bin/env bash
#
# Test Runner Script für M450 LB1
#
# Führt alle Unit Tests aus und zeigt aussagekräftigen Output
#
set -euo pipefail

echo "========================================"
echo "M450 LB1 - Unit Tests"
echo "========================================"
echo ""

# Check if pytest is available
if ! python3 -c "import pytest" 2>/dev/null; then
    echo "❌ ERROR: pytest is not installed"
    echo ""
    echo "Install with:"
    echo "  pip install -r requirements.txt"
    echo ""
    exit 1
fi

echo "Running tests..."
echo ""

# Run pytest with verbose output
pytest -v --tb=short

echo ""
echo "========================================"
echo "✓ All tests completed"
echo "========================================"
