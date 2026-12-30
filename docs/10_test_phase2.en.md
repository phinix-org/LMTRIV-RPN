---
position: 0300
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 10_test_phase2.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase2_parser.py` — RPN Syntax & Variable Hygiene Tests (Phase 2)

This module implements the **`[Test-First-Protocol:]`** and **`[Modular-Only:]`** directives, verifying [RpnParser](09_parser.md) and [InscriptionalNode](08_ast_nodes.md) operations prior to implementing Leśniewski's five proof directives.

---

## Test Coverage Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase2Parser (unittest.TestCase)"] --> T1["test_combinator_identity_and_swap<br/>(DUP, SWAP -> RPN tuple)"]
    TEST --> T2["test_quantifier_and_alpha_conversion<br/>(@p Π, free_vars, p_alpha)"]
    TEST --> T3["test_rejects_category_and_stack_errors<br/>(CategoryMismatchError, StackUnderflowError)"]
```

---

## Running Phase 1 & Phase 2 Tests
From the repository root directory:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 10_test_phase2.en.md -->

