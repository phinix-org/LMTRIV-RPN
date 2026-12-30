---
position: 0340
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 14_gates_2x2.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/gates_2x2.py` — 16 Leśniewski Dot Gates (`[2 × 2]`)

This module implements the hardware-abstraction layer (`[HAL-Priority:]`) modeling Stanisław Leśniewski's 16 two-input logic gates in `[2 × 2]` dot notation (`([A, B] / [A, B])`, directly realized in photonic hardware in *Light: Science & Applications*, `doi.org/10.1038/s41377-026-02255-z`).

---

## Gate & Signal Architecture Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    SIG["Input Signals A, B<br/>(strictly {V, U, F})"] --> VAL["LesniewskiGateBank2x2.validate_signal()"]
    VAL -- "Outside {V, U, F}" --> ERR["SemanticLeakageError"]
    VAL -- "Valid" --> GATE["DotGate2x2 (1 of 16)<br/>[2 × 2] control configuration"]
    GATE --> EVAL["Ternary Evaluator (oracle_l3.py)"]
```

---

## Class & Method Reference

* **`DotGate2x2`**: Immutable record (`frozen=True`) describing a single Leśniewski dot gate:
  * `symbol: str` — canonical alphabet identifier (`V_2`, `F_2`, `E`, `J`, `K`, `D`, `A`, `X`, `C_imp`, `L`, `B`, `R`, `I`, `G`, `H`, `M`),
  * `name: str` — functional gate name,
  * `dots: Tuple[bool, bool, bool, bool]` — 4-point `[2 × 2]` control signature for polar pairs `(VV, VF, FV, FF)`.
* **`LesniewskiGateBank2x2`**:
  * `get_gate(symbol: str) -> DotGate2x2`: retrieves a gate configuration or raises `UnknownSymbolError`.
  * `validate_signal(signal: str) -> str`: enforces the **`[No-Hardcode:]`** directive—admitting exclusively `'V'`, `'U'`, `'F'` tokens and rejecting any numeric values (`0.5`, `1`, `0`) with `SemanticLeakageError`.

<!-- End of 14_gates_2x2.en.md -->
