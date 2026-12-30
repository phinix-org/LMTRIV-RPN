---
position: 320
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 12_directives.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/directives_*.py` — Leśniewski's Five Proof Directives

These modules implement Layer III (purely syntactic inscription transformation rules) without any access to the semantic evaluator (`[HAL-Priority:]`). Every derived thesis is appended directly to [ProofNotebook](11_notebook.md) after validation by [RpnParser](09_parser.md) and [SymbolDictionary](03_dictionary.md).

---

## Directives Data Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    NOTEBOOK["ProofNotebook<br/>(Verified thesis register)"] --> CORE["LesniewskiCoreDirectives<br/>(core/directives_core.py)"]
    CORE -- "Det (Detachment)" --> NOTEBOOK
    CORE -- "Sub (Substitution)" --> NOTEBOOK
    CORE -- "Dis (Distribution)" --> NOTEBOOK
    DICT["SymbolDictionary"] --> DEF["LesniewskiDefDirective<br/>(core/directive_def.py)"]
    DEF -- "Def (New functor + thesis)" --> NOTEBOOK
    DICT --> EXT["LesniewskiExtDirective<br/>(core/directive_ext.py)"]
    EXT -- "Ext (Functor equivalence)" --> NOTEBOOK
```

---

## Class & Method Reference

* **`LesniewskiCoreDirectives` (`core/directives_core.py`)**:
  * `assert_axiom(tokens)`: parses an RPN stream and appends an initial axiom to the Notebook.
  * `rule_det(idx_premise, idx_equiv)`: **Detachment Directive (*Det*)** — derives `B` from theses `A` and `(A B E)`.
  * `rule_sub(idx_thesis, var_name, replacement_tokens)`: **Substitution Directive (*Sub*)** — substitutes an expression for a free or universally bound (`Π`) variable with capture-avoiding hygiene ([InscriptionalNode](08_ast_nodes.md)).
  * `rule_dis(idx_equiv)`: **Distribution Directive (*Dis*)** — distributes a universal quantifier across equivalence (`(A B E) @x Π` \(\to\) `(A @x Π) (B @x Π) E`).
* **`LesniewskiDefDirective` (`core/directive_def.py`)**:
  * `apply_def(new_symbol, body_tokens, cat_notation)`: **Definitional Directive (*Def*)** — registers a new functor in the dictionary and appends its definitional equivalence to the Notebook.
* **`LesniewskiExtDirective` (`core/directive_ext.py`)**:
  * `apply_ext(functor_left, functor_right)`: **Extensionality Directive (*Ext*)** — lifts equivalence `E` to two functors sharing an identical Ajdukiewicz category.

<!-- End of 12_directives.en.md -->
