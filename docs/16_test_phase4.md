---
position: 0360
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 16_test_phase4.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase4_semantics.py` — Testy 16 Bramek `[2 × 2]` i Audytora (Faza 4)

Moduł realizuje dyrektywy **`[Test-First-Protocol:]`**, **`[Modular-Only:]`** oraz **`[No-Hardcode:]`**, weryfikując kompletność 16 bramek kropkowych ([LesniewskiGateBank2x2](14_gates_2x2.md)), interferencję falową `S_int` oraz czystość symboliki `{V, U, F}` w audytorze ([TernaryOracleL3](15_oracle_l3.md)).

---

## Graf Pokrycia Testowego (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase4Semantics (unittest.TestCase)"] --> T1["test_sixteen_dot_gates_completeness<br/>(16 unikalnych sygnatur [2 × 2])"]
    TEST --> T2["test_wave_interference_and_derived_connectives<br/>(S_int(V,F)=U, K, A, C_imp, B)"]
    TEST --> T3["test_blocks_numeric_leakage<br/>(SemanticLeakageError dla '0.5' i '1')"]
```

---

## Uruchomienie Pełnego Zestawu Testów (Fazy 1–4)
Z poziomu katalogu głównego repozytorium:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 16_test_phase4.pl.md -->
