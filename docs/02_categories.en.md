---
position: 0220
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 02_categories_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/categories.py` — Ajdukiewicz Semantic Categories

This module implements Layer I (Kazimierz Ajdukiewicz's categorial grammar) as an immutable data structure **`AjdukiewiczCategory`**. It protects the kernel against Curry's paradox (the fixed-point combinator `Y`) and prevents mixing concrete names (`n`) with sentences (`s`).

---

## Data Flow & Reduction Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    STR["YAML / Text Notation<br/>e.g., 's/(n,n)'"] --> PARSE["AjdukiewiczCategory.from_notation()"]
    PARSE --> CAT["AjdukiewiczCategory Instance<br/>result='s', args=('n','n')"]
    STACK["RPN Stack Arguments<br/>(n, n)"] --> APPLY["cat.apply(given_args)"]
    CAT --> APPLY
    APPLY -- "Match" --> RES["Reduced Category: 's'"]
    APPLY -- "Mismatch" --> ERR["CategoryMismatchError"]
```

---

## Class & Method Reference (`AjdukiewiczCategory`)

* **Immutable Attributes (`frozen=True`):**
  * `result: Optional[AjdukiewiczCategory]` — resulting category of a functor (`None` for atoms),
  * `args: Tuple[AjdukiewiczCategory, ...]` — tuple of expected argument categories,
  * `atom: str` — primitive category symbol (`'s'` for sentences, `'n'` for concrete names).
* **Factory Methods & Parser:**
  * `sentence() -> AjdukiewiczCategory`: returns the atomic sentence category `s`.
  * `name() -> AjdukiewiczCategory`: returns the atomic name category `n`.
  * `functor(result, args) -> AjdukiewiczCategory`: builds a functor category `result/(args)`.
  * `from_notation(notation: str) -> AjdukiewiczCategory`: parses strings loaded from YAML (e.g., `'s'`, `'n'`, `'s/s'`, `'s/(s,s)'`, `'s/(n,n)'`, `'n/n'`).
* **Reduction Methods:**
  * `is_atomic() -> bool` and `arity() -> int`: inspects category kind and stack arity.
  * `apply(given_args) -> AjdukiewiczCategory`: validates argument types popped from the RPN stack and returns the reduced fraction or raises `CategoryMismatchError`.

<!-- End of 02_categories_en.md -->
