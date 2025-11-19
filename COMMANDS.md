# 📋 COMMAND CHEAT SHEET - Für Lehrer-Präsentation

## 1️⃣ Setup (einmalig)

```bash
cd /Users/milanje/Downloads/Modul450-main
python3 -m pip install --user pytest==8.2.2 mutmut==2.4.5
```

**Nach Installation, Tools im PATH:**
```bash
export PATH="$HOME/Library/Python/3.9/bin:$PATH"
```

**Oder verwende volle Pfade (siehe unten)**

---

## 2️⃣ Alle Tests ausführen

**Mit PATH gesetzt:**
```bash
pytest -v
```

**ODER mit vollem Pfad:**
```bash
$HOME/Library/Python/3.9/bin/pytest -v
```

**Erwartetes Ergebnis:** 13 passed ✅

---

## 3️⃣ Einzelne Test-Suites

### Unit Test 1: Mocking + Branches
```bash
$HOME/Library/Python/3.9/bin/pytest tests/test_unit1_mock_and_branches.py -v
```
**Ergebnis:** 4 passed (inkl. 2 Mocking-Tests)

### Unit Test 2: Mutation Testing
```bash
$HOME/Library/Python/3.9/bin/pytest tests/test_unit2_mutation_testing.py -v
```
**Ergebnis:** 6 passed

### Unit Test 3: TDD (undo feature)
```bash
$HOME/Library/Python/3.9/bin/pytest tests/test_unit3_tdd_undo.py -v
```
**Ergebnis:** 3 passed

---

## 4️⃣ Mutation Testing ausführen (dauert 1-3 Min)

```bash
$HOME/Library/Python/3.9/bin/mutmut run --paths-to-mutate=tictactoe/board.py --runner="$HOME/Library/Python/3.9/bin/pytest -x -q --tb=no"
```

**Erwartetes Ergebnis:**
```
72/72  🎉 58  ⏰ 0  🤔 0  🙁 14  🔇 0
```

**Bedeutung:** 
- 58 von 72 Mutanten getötet = **80.6% Mutation Score** ✅
- 🎉 = Killed (Test hat Mutation erkannt)
- 🙁 = Survived (Mutation wurde nicht erkannt)

---

## 5️⃣ Mocking beweisen

Zeige dem Lehrer Test-Code:
```bash
cat tests/test_unit1_mock_and_branches.py | grep -A 20 "test_mock_repository"
```

**Wichtige Zeilen:**
- Zeile 100: `with patch("tictactoe.game.repository.save_game")` ← Mock
- Zeile 126: `assert "test_game_123" not in repository._MEM` ← DB nicht kontaktiert

---

## 6️⃣ Code-Komplexität zeigen

### board.py (getestet, 70 Zeilen)
```bash
cat tictactoe/board.py
```

Branches:
- `make_move()`: 4 if-Bedingungen (Zeilen 23-28)
- `status()`: 4 Pfade (Zeilen 47-56)
- `winner()`: 8 Gewinnlinien (Zeilen 36-44)
- `undo_move()`: 4 Pfade (Zeilen 59-69)

---

## 7️⃣ Automatisierung zeigen

```bash
cat run_tests.sh
```

---

## 🎯 SCHNELL-DEMO (5 Minuten)

```bash
# 1. Tests ausführen
$HOME/Library/Python/3.9/bin/pytest -v

# 2. Mocking-Test einzeln
$HOME/Library/Python/3.9/bin/pytest tests/test_unit1_mock_and_branches.py::test_mock_repository_no_db_contact -v

# 3. Mutation Testing (optional, dauert länger)
$HOME/Library/Python/3.9/bin/mutmut run --paths-to-mutate=tictactoe/board.py --runner="$HOME/Library/Python/3.9/bin/pytest -x -q --tb=no"
```

---

## 🎮 Das Spiel spielen

```bash
python3 play_game.py
```

Oder direkt:
```bash
./play_game.py
```

---

## 📊 Erwartete Ergebnisse

| Was | Ergebnis |
|-----|----------|
| Alle Tests | 13/13 passed ✅ |
| Unit Test 1 | 4/4 passed (Mocking funktioniert) |
| Unit Test 2 | 6/6 passed (Mutation-ready) |
| Unit Test 3 | 3/3 passed (TDD) |
| Mutation Score | 58/72 = 80.6% 🎉 |

