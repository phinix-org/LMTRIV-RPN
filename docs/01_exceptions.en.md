---
position: 00210
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 01_exceptions_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/exceptions.py` — Kernel Exception Hierarchy

This module implements the **`[Fail-Safe-Design:]`** directive by providing a closed hierarchy of exception classes for the entire `LMTRIV-RPN` verifier. It has zero external dependencies.

---

## Class Hierarchy Graph (`[Flow-And-Reasoning-Graphs:]`)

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

## Class Reference

* **`LmtrivError(Exception)`**: Base exception class for the kernel. Stores a diagnostic message (`message: str`) and the optional offending token (`token: str`).
* **`UnknownSymbolError`**: Raised by `SymbolDictionary` and `RpnParser` whenever an undeclared identifier appears (`[Dictionary-Driven-Logic:]`).
* **`SymbolAlreadyExistsError`**: Raised upon any attempt to overwrite or re-register an existing entry in the dictionary or Notebook (`Def`).
* **`CategoryMismatchError`**: Raised by the Ajdukiewicz category engine when functor fractions or arities do not match.
* **`StackUnderflowError`**: Raised when a combinator (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`) or functor is invoked on an insufficient RPN stack.
* **`DirectiveViolationError`**: Raised by `ProofKernel` when a candidate theorem violates any of Leśniewski's five directives (`Det`, `Sub`, `Dis`, `Def`, `Ext`).
* **`SemanticLeakageError`**: Raised by the audit layer upon detecting any state outside `{V, U, F}` or forbidden arithmetic (`[No-Hardcode:]`).

<!-- End of 01_exceptions_en.md -->
