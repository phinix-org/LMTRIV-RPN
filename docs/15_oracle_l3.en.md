---
position: 0350
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 15_oracle_l3.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/oracle_l3.py` — Ternary Semantic Auditor (`V, U, F`)

This module implements an independent semantic oracle (`[HAL-Priority:]`, `[No-Hardcode:]`) used strictly for regression verification and truth-table inspection over pure symbols `{V, U, F}`—completely free of numeric ordering or arithmetic.

---

## Connective Derivation Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    IN["Input Signals A, B ∈ {V, U, F}"] --> VAL["LesniewskiGateBank2x2.validate_signal()"]
    VAL --> PRIM["Primitive transition tables:<br/>E, B_V, S_int"]
    PRIM --> NEG["Symmetric Negation N:<br/>E(a, F)"]
    PRIM --> CONJ["Conjunction K:<br/>S_int(BothV, NoneF)"]
    NEG --> CONJ
    NEG --> ALT["Alternation A:<br/>N(K(N(a), N(b)))"]
    CONJ --> ALT
    CONJ --> IMP["Implication C_imp (Ł3):<br/>E(a, K(a, b))"]
    IMP --> REP["Converse Implication B:<br/>C_imp(b, a)"]
```

---

## Class & Method Reference (`TernaryOracleL3`)

* **Primitive Tables (`E_TABLE`, `BV_TABLE`, `SINT_TABLE`):** Explicit mappings over symbol tuples `('V', 'U', 'F')` without numeric values.
* **`eval_unary(op: str, a: str) -> str`**: Evaluates unary operators (`B_V` or negation `N`).
* **`eval_binary(op: str, a: str, b: str) -> str`**: Evaluates primitive (`E`, `S_int`) and derived (`K`, `A`, `C_imp`, `B`) functors directly via their combinatorial definitions from the minimal base `{E, B_V, S_int}`.

<!-- End of 15_oracle_l3.en.md -->
