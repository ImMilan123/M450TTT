# 🎯 ANLEITUNG FÜR LEHRER-PRÄSENTATION

## ⚡ SETUP

```bash
cd /Users/milanje/Downloads/Modul450-main
pip install --user pytest mutmut
```

**Alternative mit venv:**
```bash
cd /Users/milanje/Downloads/Modul450-main
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

---

## 🧪 TESTS AUSFÜHREN

### Alle Tests:
```bash
pytest -v
```
**Ergebnis: 13 Tests PASSED ✅**

### Einzeln:
```bash
pytest tests/test_unit1_mock_and_branches.py -v    # Unit Test 1
pytest tests/test_unit2_mutation_testing.py -v     # Unit Test 2  
pytest tests/test_unit3_tdd_undo.py -v             # Unit Test 3
```

---

## 📊 WAS DU DEM LEHRER ZEIGEN MUSST

### **1. UNIT TEST 1 - Mock + White-Box (Faktor 3)**

**Code:** `tests/test_unit1_mock_and_branches.py`

**Sage:**
> "Ich teste 3 Funktionen mit insgesamt 13 Pfaden:
> - make_move(): 5 Pfade (3× if + 1× or)
> - status(): 4 Pfade (if + 2× elif)
> - winner(): 4 Pfade (for + if + and)
> Das sind >5 Pfade → Faktor 3"

**Zeige:**
- Zeile 118: `with patch(...)` → **Mocking der DB**
- Zeile 36-42: Position -1, 9 → **Boundary Value Analysis**
- Zeile 64-102: X_WINS, O_WINS, DRAW → **Alle Branches**

**Komplexität zeigen:**
```bash
cat tictactoe/board.py
```
Zeile 23-28: make_move() → zähle if-statements + or

---

### **2. UNIT TEST 2 - Spezielles (Faktor 3)**

**Code:** `tests/test_unit2_mutation_testing.py`

**Sage:**
> "Meine Idee: Mutation Testing. Das testet nicht nur den Code, sondern die Qualität der Tests selbst. mutmut ändert automatisch den Code (mutiert ihn) und prüft ob meine Tests die Fehler finden."

**Zeige Tests:**
```bash
pytest tests/test_unit2_mutation_testing.py -v
```
→ 6 Tests PASSED

**Mutation Testing:**

```bash
mutmut run --paths-to-mutate=tictactoe/board.py --runner="pytest -x -q --tb=no"
```

**Ergebnis ablesen (letzte Zeile):**
```
72/72  🎉 58  ⏰ 0  🤔 0  🙁 14  🔇 0
```
→ **58 von 72 Mutanten getötet = 80.6% Score** ✅

**Was ist Mutation Testing?**
> "mutmut ändert automatisch den Code (z.B. == zu !=) und prüft ob meine Tests die Fehler finden. 58 von 72 Mutanten wurden getötet = 80.6% Score. Das beweist: Meine Tests sind robust!"

---

### **3. UNIT TEST 3 - TDD (Faktor 2)**

**Sage:**
> "TDD: Zuerst Tests geschrieben, dann undo_move() implementiert."

**Zeige:**
- Tests: `test_unit3_tdd_undo.py`
- Code: `board.py` Zeile 59-69
- Fehler-Doku: `M450_LB1_Unittest_Fehler.csv`

---

### **4. AUTOMATISIERUNG (Faktor 3)**

**Sage:**
> "GitHub Actions: Tests laufen automatisch bei Push."

**Zeige:** `.github/workflows/python-tests.yml`

---

## 🔍 WENN LEHRER CODE ÄNDERT

Tests finden die Fehler automatisch:

**Beispiel:** Lehrer löscht Zeile 60 in `board.py`
```bash
pytest -v
```
→ Tests schlagen fehl ✅

---

## 📋 BEWERTUNG

| Kriterium | Faktor |
|-----------|--------|
| Test 1: Mock + White-Box (13 Pfade) | **3** |
| Test 2: Mutation Testing | **3** |
| Test 3: TDD (4 Pfade) | **2** |
| Automatisierung (GitHub Actions) | **3** |

**Note: 5.5-6.0** 🏆

