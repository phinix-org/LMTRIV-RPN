---
position: 0310
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 11_notebook.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/notebook.py` — Proof Notebook (`ProofNotebook`)

This module implements the immutable register of proven theses (**Leśniewski's Notebook**), admitting exclusively verified syntax trees ([InscriptionalNode](08_ast_nodes.md)) of sentence category `s` ([AjdukiewiczCategory](02_categories.md)).

---

## Data Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    AST["InscriptionalNode (category 's')"] --> APP["ProofNotebook.append_thesis()"]
    RULE["Rule name + premise indices"] --> APP
    APP --> CHECK{"str(ast.category()) == 's'?"}
    CHECK -- "Yes" --> ENTRY["ThesisEntry (index, ast, rule, premises)"]
    CHECK -- "No" --> ERR["CategoryMismatchError"]
    ENTRY --> LIST["Internal register _theses"]
```

---

## Class & Method Reference

* **`ThesisEntry`**: Immutable record (`frozen=True`) storing the sequential thesis index (`index`), syntax tree (`ast`), applied rule or axiom label (`rule`), and premise index tuple (`premises`).
* **`ProofNotebook`**:
  * `append_thesis(ast, rule, premises) -> ThesisEntry`: validates sentence category `s` and appends a new entry to the Notebook.
  * `get(index: int) -> ThesisEntry`: retrieves a thesis entry or raises `DirectiveViolationError` on an invalid index.
  * `count() -> int` and `all_entries() -> List[ThesisEntry]`: inspection methods for the directives engine and orchestrator.

<!-- End of 11_notebook.en.md -->
