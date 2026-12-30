---
position: 0290
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 09_parser.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/parser.py` — Deterministic RPN Parser and Stack Combinators

This module implements Layer I translation of an RPN token stream into an immutable abstract syntax tree ([InscriptionalNode](08_ast_nodes.md)). To preserve single responsibility (`[Modular-Only:]`), parsing is structured across three collaborating classes inside `core/`.

---

## Token Processing Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    IN["RPN Token Stream<br/>e.g., ['p', 'DUP', 'E', '@p', 'Π']"] --> PARSER["RpnParser.parse()"]
    PARSER --> LOOKUP["SymbolDictionary.get(tok)"]
    LOOKUP -- "CONSTANT / VARIABLE" --> ATOM["Push AtomNode to stack"]
    LOOKUP -- "COMBINATOR" --> STACK["RpnStackCombinators.apply_combinator()<br/>(core/stack_ops.py)"]
    LOOKUP -- "FUNCTOR" --> APP["AppNode + Ajdukiewicz reduction"]
    LOOKUP -- "Suffix @var Π" --> QUANT["RpnQuantifierBinder.bind_universal()<br/>(core/quantifier_ops.py)"]
    ATOM --> CHECK{"len(stack) == 1?"}
    STACK --> CHECK
    APP --> CHECK
    QUANT --> CHECK
    CHECK -- "Yes" --> AST["Root InscriptionalNode"]
    CHECK -- "No" --> ERR["CategoryMismatchError"]
```

---

## Class & Module Reference

* **`RpnParser` (`core/parser.py`)**: Main parser validating every token against the closed [SymbolDictionary](03_dictionary.md) and reducing the expression into a single AST root.
* **`RpnStackCombinators` (`core/stack_ops.py`)**: Stateless helper executing local stack combinators (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`) with minimum stack-depth checks (`StackUnderflowError`).
* **`RpnQuantifierBinder` (`core/quantifier_ops.py`)**: Helper handling `@<var> Π` variable binding, verifying that the bound identifier is a declared variable and that the body has sentence category `s`.

<!-- End of 09_parser.en.md -->

