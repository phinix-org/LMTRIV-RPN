---
position: 0290
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 09_parser.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/parser.py` — Deterministyczny Parser RPN i Kombinatory Stosowe

Moduł implementuje Warstwę I translacji strumienia tokenów RPN do niemutowalnego drzewa składniowego ([InscriptionalNode](08_ast_nodes.md)). Dla zachowania zasady pojedynczej odpowiedzialności (`[Modular-Only:]`) logika parsera została podzielona na trzy współpracujące klasy w `core/`.

---

## Graf Przepływu Przetwarzania Tokenów (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    IN["Strumień tokenów RPN<br/>np. ['p', 'DUP', 'E', '@p', 'Π']"] --> PARSER["RpnParser.parse()"]
    PARSER --> LOOKUP["SymbolDictionary.get(tok)"]
    LOOKUP -- "CONSTANT / VARIABLE" --> ATOM["AtomNode na stos"]
    LOOKUP -- "COMBINATOR" --> STACK["RpnStackCombinators.apply_combinator()<br/>(core/stack_ops.py)"]
    LOOKUP -- "FUNCTOR" --> APP["AppNode + redukcja Ajdukiewicza"]
    LOOKUP -- "Sufiks @var Π" --> QUANT["RpnQuantifierBinder.bind_universal()<br/>(core/quantifier_ops.py)"]
    ATOM --> CHECK{"len(stack) == 1?"}
    STACK --> CHECK
    APP --> CHECK
    QUANT --> CHECK
    CHECK -- "Tak" --> AST["Korzeń InscriptionalNode"]
    CHECK -- "Nie" --> ERR["CategoryMismatchError"]
```

---

## Opis Klas i Modułów

* **`RpnParser` (`core/parser.py`)**: Główny parser weryfikujący każdy token względem zamkniętego słownika [SymbolDictionary](03_dictionary.md) i redukujący wyrażenie do pojedynczego korzenia AST.
* **`RpnStackCombinators` (`core/stack_ops.py`)**: Bezstanowa klasa wykonująca lokalne kombinatory stosowe (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`) z kontrolą minimalnej głębokości stosu (`StackUnderflowError`).
* **`RpnQuantifierBinder` (`core/quantifier_ops.py`)**: Klasa obsługująca wiązanie zmiennej `@<var> Π`, weryfikująca jej rejestrację jako zmiennej oraz kategorię zdaniową `s` ciała formuły.

<!-- End of 09_parser.pl.md -->
