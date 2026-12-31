---
position: 0120
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN
Path: /
File: AI_CONTEXT.md
Version: 0.9.0
Created: 2026-12-29
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# AI_CONTEXT.md — Session Checkpoint & API Map

Current stage: **Phase 5 Complete — Full Protothetic (A1–A4, D1–D9), Ontology (ε, =), and Mereology (cz, ing, zw, Kl) Verified (`v0.2.0`)** (`[RPN-STEP-106]`).

## 1. Completed Phases (`main` branch)

* **Phases 1–4 (`v0.1.0` — `HUMAN-VERIFIED`):** Full syntactic kernel (`core/`), CLI runner (`cli/lmtriv_rpn.py`), 16 dot gates `[2x2]`, ternary semantic auditor, and `LmtrivBenchmarkRunner` (`lmtriv -b`).
* **Phase 5 (`v0.2.0` — `AGENT-GEN`):**
  * `config/axioms_protothetic.yaml` (`v0.2.2`) — Full Ternary Protothetic axioms (`A1–A4`) and definitions (`D1–D9`: `N, I_op, B_F, K, A_alt, C_imp, B, J, X_bin`).
  * `config/axioms_ontology_mereo.yaml` (`v0.2.2`) — Full Ontology (`ε, =`) and Mereology (`cz, ing, zw, Kl`) schemas.
  * `sandbox/axiom_loader.py` (`v0.1.0`) — `YamlAxiomLoader(yaml_path).load_into(dictionary, notebook)`.
  * `tests/test_phase5_axioms.py` (`v0.2.0`) — `TestPhase5Axioms` (16/16 tests `OK`).

## 2. Recommended Commit Message

```text
[RPN-STEP-106] Complete Phase 5 full Protothetic (D1-D9), Ontology, and Mereology YAML suites
```

<!-- End of AI_CONTEXT.md -->
