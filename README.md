# M450 LB1 - Tic-Tac-Toe Unit Testing

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run all tests
pytest -v

# 3. Run mutation testing (optional, takes 1-3 minutes)
./run_mutation_tests.sh

# 4. Play the game
python3 play_game.py
```

## 📁 Projektstruktur

```
.
├── tictactoe/              # Hauptcode
│   ├── board.py           # Board-Logik (wird getestet)
│   ├── game.py            # Game-Logik mit DB-Calls
│   └── repository.py      # DB-Abstraktion (wird gemockt)
├── tests/                  # Unit Tests
│   ├── test_unit1_mock_and_branches.py    # Mocking + Branches
│   ├── test_unit2_mutation_testing.py     # Mutation Testing
│   └── test_unit3_tdd_undo.py             # TDD Feature
└── run_mutation_tests.sh   # Mutation Testing Script
```

## 📊 Test-Übersicht

| Test | Beschreibung | Tests | Kriterien |
|------|-------------|-------|-----------|
| Unit 1 | Mock + Branches | 4 | Mocking, Branch Coverage, BVA |
| Unit 2 | Mutation Testing | 6 | Robustheit, Mutation Score |
| Unit 3 | TDD (undo) | 3 | Design → Tests → Implementierung |

**Total: 13 Tests**

## ✅ Ergebnisse

- **Alle Tests bestanden**: 13/13 ✅
- **Mocking funktioniert**: DB wird nicht kontaktiert ✅
- **Mutation Score**: 58/72 = 80.6% 🎉

## 📖 Für Präsentation

→ **Öffne ANLEITUNG.md** ← Alle Befehle & Erklärungen für Lehrer

## 🔧 Automatisierung

- ✅ `run_tests.sh` - Führt alle Tests aus
- ✅ `run_mutation_tests.sh` - Mutation Testing (80.6% Score)

