---
position: 0230
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 03_dictionary_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/dictionary.py` — Closed Symbol Dictionary

This module enforces the **`[Dictionary-Driven-Logic:]`** and **`[Single-Source-of-Truth:]`** directives. No symbol, variable, combinator, or functor may appear in an RPN expression unless explicitly registered beforehand in **`SymbolDictionary`**.

---

## Data Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    YAML["config/base_alphabet.yaml"] --> LOADER["YamlConfigLoader"]
    DEF["Definitional Directive (Def)"] --> DICT["SymbolDictionary"]
    LOADER -- "register()" --> DICT
    DICT -- "get(token)" --> PARSER["RpnParser"]
    DICT -- "Missing token" --> ERR1["UnknownSymbolError"]
    DICT -- "Duplicate token" --> ERR2["SymbolAlreadyExistsError"]
```

---

## Class & Method Reference

* **`SymbolRole(Enum)`**: Classifies the syntactic role of an inscription:
  * `CONSTANT` — ternary constants (`V`, `U`, `F`) or constant names,
  * `VARIABLE` — explicitly declared variables (e.g., `p`, `q`, `r`, `A`, `b`),
  * `PRIMITIVE_FUNCTOR` — primitive functors (`E`, `B_V`, `S_int`, `ε`, `cz`),
  * `DEFINED_FUNCTOR` — macro-inscriptions registered via directive `Def` (`N`, `K`, `A`, `C_imp`, `=`, `ing`),
  * `COMBINATOR` — local stack operators (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`),
  * `QUANTIFIER` — universal quantifier `Π` (with binder `@x`).
* **`SymbolEntry`**: Immutable record (`frozen=True`) holding `token`, `role`, `category` (`Optional[AjdukiewiczCategory]`), `definition` (token tuple for `DEFINED_FUNCTOR`), and `description`.
* **`SymbolDictionary`**:
  * `register(...) -> SymbolEntry`: registers a new inscription; blocks overwriting existing entries by raising `SymbolAlreadyExistsError`.
  * `get(token: str) -> SymbolEntry`: retrieves an entry or raises `UnknownSymbolError`.
  * `contains(token: str) -> bool`, `list_by_role(role: SymbolRole) -> List[SymbolEntry]`, `total_count() -> int`: inspection helpers for the parser, orchestrator, and reporting layer.

<!-- End of 03_dictionary_en.md -->

