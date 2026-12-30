---
position: 0120
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN
Path: /
File: AI_CONTEXT.md
Version: 0.7.0
Created: 2026-12-29
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# AI_CONTEXT.md — Session Checkpoint & API Map

Current stage: **Stage 4 Complete — Reference Kernel & End-to-End Benchmarks (`lmtriv -b`) Verified** (`[RPN-STEP-085]`).

## 1. Complete Verified Architecture (`main` branch)

* **Phase 1 (Technical Envelope):** `pyproject.toml`, `config/base_alphabet.yaml`, `core/exceptions.py`, `core/categories.py`, `core/dictionary.py`, `core/orchestrator.py`, `cli/lmtriv_rpn.py` (`v0.2.0`), `sandbox/yaml_loader.py`, `tests/test_phase1_envelope.py`.
* **Phase 2 (RPN Syntax & AST):** `core/ast_nodes.py`, `core/stack_ops.py`, `core/quantifier_ops.py`, `core/parser.py`, `tests/test_phase2_parser.py`.
* **Phase 3 (Proof Notebook & 5 Directives):** `core/notebook.py`, `core/directives_core.py`, `core/directive_def.py` (`v0.1.2`), `core/directive_ext.py`, `tests/test_phase3_directives.py`.
* **Phase 4 (16 Dot Gates [2x2] & L3 Auditor):** `core/gates_2x2.py`, `core/oracle_l3.py`, `tests/test_phase4_semantics.py`.
* **Stage 4 (End-to-End Benchmarks):** `sandbox/benchmark_runner.py` (`LmtrivBenchmarkRunner.run_all()`), CLI flag `-b / --benchmark` (`lmtriv -b`).

## 2. Recommended Commit Message

```text
[RPN-STEP-085] Add LmtrivBenchmarkRunner, CLI -b flag, and finalize v0.1.0 reference verifier
```

<!-- End of AI_CONTEXT.md -->
