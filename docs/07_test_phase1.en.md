---
position: 0270
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 07_test_phase1_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase1_envelope.py` — Technical Envelope Tests (Phase 1)

This module implements the **`[Test-First-Protocol:]`** and **`[Modular-Only:]`** directives, verifying the entire technical envelope prior to building the RPN parser and proof directives kernel.

---

## Test Coverage Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase1Envelope (unittest.TestCase)"] --> T1["test_ajdukiewicz_categories...<br/>(s/(s,s), s/(n,n), CategoryMismatchError)"]
    TEST --> T2["test_dictionary_rejects...<br/>(SymbolAlreadyExistsError, UnknownSymbolError)"]
    TEST --> T3["test_yaml_loader_populates...<br/>(27 tokens from base_alphabet.yaml)"]
    TEST --> T4["test_orchestrator_validates...<br/>(requires V, U, F, E, B_V, S_int)"]
    TEST --> T5["test_cli_runner_snapshot...<br/>(exit codes 0 and 1 for lmtriv)"]
```

---

## Running the Test Suite
From the repository root directory:
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 07_test_phase1_en.md -->




