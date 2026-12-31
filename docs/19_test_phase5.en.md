---
position: 0390
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 19_test_phase5.en.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase5_axioms.py` — Declarative Axiom Suites Tests (Phase 5)

This module implements the **`[Test-First-Protocol:]`**, **`[Modular-Only:]`**, and **`[Single-Source-of-Truth:]`** directives, verifying the loading of YAML axiom and definition suites ([YamlAxiomLoader](18_axiom_loader.md)) into the Proof Notebook ([ProofNotebook](11_notebook.md)) and automated theorem derivation.

---

## Test Coverage Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase5Axioms (unittest.TestCase)"] --> T1["test_loads_protothetic_axioms_and_derives_thesis<br/>(6 items from axioms_protothetic.yaml + Sub/Det)"]
    TEST --> T2["test_loads_ontology_and_mereology_axioms<br/>(4 items from axioms_ontology_mereo.yaml: ε, cz)"]
    TEST --> T3["test_missing_axiom_file_raises_error<br/>(LmtrivError on missing file)"]
```

---

## Running the Full Test Suite (Phases 1–5)
From the repository root directory:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 19_test_phase5.en.md -->

