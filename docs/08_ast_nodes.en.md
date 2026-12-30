---
position: 0105
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 08_ast_nodes.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/ast_nodes.py` — Inscriptional Abstract Syntax Tree (AST)

This module defines immutable AST nodes produced after parsing an RPN token stream via [RpnParser](09_parser.md). See also [AjdukiewiczCategory](02_categories.md) and the closed symbol registry [SymbolDictionary](03_dictionary.md).

---

## Hierarchy & Variable Hygiene Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    BASE["InscriptionalNode (ABC)<br/>category(), to_rpn(), free_vars(), substitute()"] --> ATOM["AtomNode<br/>(Constant or dictionary variable)"]
    BASE --> APP["AppNode<br/>(Functor application to arguments)"]
    BASE --> FORALL["ForallNode<br/>(Quantification: body @var Π)"]
    FORALL --> CHECK{"bound_var in replacement.free_vars()?"}
    CHECK -- "Yes (capture risk)" --> ALPHA["Alpha-conversion: var -> var_alpha"]
    CHECK -- "No (safe)" --> SUB["Recursive substitute() in body"]
```

---

## Class & Method Reference

* **`InscriptionalNode(ABC)`**: Abstract base class enforcing four core inscriptional operations: `category()`, `to_rpn()`, `free_vars()`, and `substitute(var_name, replacement)`.
* **`AtomNode`**: Immutable leaf representing a primitive constant (`V`, `U`, `F`) or a registered variable (`is_variable=True`).
* **`AppNode`**: Functor application node (`functor_token`) applied to a tuple of sub-expressions (`args`). Its `category()` method validates stack types via `functor_category.apply()`.
* **`ForallNode`**: Leśniewski universal quantifier node (`<body> @<bound_var> Π`). Its `substitute()` method prevents variable capture via automatic \(\alpha\)-conversion (`var_alpha`).

<!-- End of 08_ast_nodes.en.md -->

