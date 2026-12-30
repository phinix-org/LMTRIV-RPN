---
position: 0370
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 17_benchmark_runner.en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/benchmark_runner.py` — Automated Proof Benchmarks

This outer integration module connects the syntactic proof kernel ([LesniewskiCoreDirectives](12_directives.md), [ProofNotebook](11_notebook.md)) with the hardware-semantic layer ([LesniewskiGateBank2x2](14_gates_2x2.md), [TernaryOracleL3](15_oracle_l3.md)) under a single `lmtriv -b` command.

---

## Benchmark Execution Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CLI["cli/lmtriv_rpn.py<br/>(Flag -b / --benchmark)"] --> RUNNER["LmtrivBenchmarkRunner.run_all()"]
    RUNNER --> B1["Benchmark 1: Syntactic Kernel<br/>(AXIOM, Sub, Det, Def -> ProofNotebook)"]
    RUNNER --> B2["Benchmark 2: HAL & L3 Layer<br/>(16 [2 × 2] gates, S_int(V,F)=U, C_imp(U,U)=V)"]
    B1 --> REP["Text report to stdout"]
    B2 --> REP
```

---

## Class & Method Reference (`LmtrivBenchmarkRunner`)

* **`__init__(dictionary: SymbolDictionary)`**: Accepts an initialized symbol dictionary ([SymbolDictionary](03_dictionary.md)).
* **`run_all() -> List[str]`**: Sequentially executes two deterministic verification scenarios:
  1. **Benchmark 1 (Protothetic):** asserts initial axioms, performs substitution (`Sub`), detachment (`Det`), and registers symmetric negation `N` via `Def`.
  2. **Benchmark 2 (16 `[2 × 2]` Gates & `S_int` Interference):** verifies the complete 16-gate bank and derives the interference node `U` from polar inputs `V` and `F`.

<!-- End of 17_benchmark_runner.en.md -->

