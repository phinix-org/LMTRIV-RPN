---
position: 0330
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 13_test_phase3.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase3_directives.py` — Leśniewski's Five Directives Tests (Phase 3)

This module implements the **`[Test-First-Protocol:]`** and **`[Modular-Only:]`** directives, verifying all five inference rules ([LesniewskiCoreDirectives](12_directives.md), `LesniewskiDefDirective`, `LesniewskiExtDirective`) operating on the Proof Notebook ([ProofNotebook](11_notebook.md)).

---

## Test Coverage Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase3Directives (unittest.TestCase)"] --> T1["test_sub_and_det_derivation<br/>(Sub + Det -> derives V)"]
    TEST --> T2["test_dis_def_and_ext_directives<br/>(Dis, Def N, Ext N B_V)"]
```

---

## Running Phase 1–3 Tests
From the repository root directory:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 13_test_phase3.en.md -->

