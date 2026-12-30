---
position: 0210
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 01_exceptions_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/exceptions.py` — Hierarchia Wyjątków Jądra

Moduł realizuje dyrektywę **`[Fail-Safe-Design:]`**, dostarczając zamkniętą hierarchię klas wyjątków dla całego weryfikatora `LMTRIV-RPN`. Moduł nie posiada żadnych zewnętrznych zależności.

---

## Graf Hierarchii Klas (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
classDiagram
    direction LR

    Exception <|-- LmtrivError
    LmtrivError <|-- UnknownSymbolError
    LmtrivError <|-- SymbolAlreadyExistsError
    LmtrivError <|-- CategoryMismatchError
    LmtrivError <|-- StackUnderflowError
    LmtrivError <|-- DirectiveViolationError
    LmtrivError <|-- SemanticLeakageError

    class LmtrivError {
        +str message
        +str token
        +__init__(message: str, token: str = "") -> None
    }
```
---

## Opis Klas

* **`LmtrivError(Exception)`**: Bazowa klasa wyjątku jądra. Przechowuje czytelny komunikat (`message: str`) oraz opcjonalny fragment inskrypcji (`token: str`), który wywołał odrzucenie kroku.
* **`UnknownSymbolError`**: Rzucany przez `SymbolDictionary` i `RpnParser`, gdy w wyrażeniu pojawi się niezadeklarowany identyfikator (`[Dictionary-Driven-Logic:]`).
* **`SymbolAlreadyExistsError`**: Rzucany przy próbie powtórnej rejestracji lub nadpisania istniejącego symbolu w słowniku lub Zeszycie (`Def`).
* **`CategoryMismatchError`**: Rzucany przez kalkulator kategorii Ajdukiewicza przy niezgodności ułamków lub arności funktora.
* **`StackUnderflowError`**: Rzucany przy próbie wykonania kombinatora (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`) lub funktora na zbyt płytkim stosie RPN.
* **`DirectiveViolationError`**: Rzucany przez `ProofKernel`, gdy kandydat na tezę łamie którąkolwiek z pięciu dyrektyw Leśniewskiego (`Det`, `Sub`, `Dis`, `Def`, `Ext`).
* **`SemanticLeakageError`**: Rzucany przez warstwę audytu przy wykryciu stanu spoza zbioru `{V, U, F}` lub próbie operacji arytmetycznych (`[No-Hardcode:]`).

<!-- End of 01_exceptions_pl.md -->
