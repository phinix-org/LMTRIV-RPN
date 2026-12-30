---
position: 0130
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: CODING_STANDARDS_en.md
Version: 0.3.0
Created: 2026-12-28
Last Modified: 2026-12-29
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# LMTRIV-RPN — Code of Programming, Audit, and Contribution Standards

This document establishes the strict engineering rigor for all creators, contributors, and AI agents working on the **`LMTRIV-RPN`** repository. Directive identifiers in the format `**[Directive:]**` constitute the immutable metalanguage of the project (shared identically between the PL and EN versions).

---

## Block G1: Artifact Hygiene and File Ownership

* **`[Full-File-Only:]`** Every generated or modified file must be delivered in full (partial patches are forbidden) and kept within a limit of **100–150 lines** to guarantee complete auditability.
* **`[Header-And-Footer-Integrity:]`** Every `.py` and `.md` file must begin with a complete metadata header (project, relative path, file name, version, creation date, modification date, ownership) and end with the comment `End of <filename>`.
* **`[Code-Ownership-Comments:]`** Every class and file must carry an explicit verification status marker (`AGENT-GEN` or `HUMAN-VERIFIED`).

---

## Block G2: Process, Commit, and Contribution Discipline

* **`[One-Problem-Per-Step:]`** Solve strictly one isolated problem per step. Combining multiple fixes or unrelated threads in a single iteration is prohibited to prevent cascading errors.
* **`[Atomic-Changes:]`** A single work step and a single repository commit cover exactly one logical unit (one module or one atomic fix).
* **`[Commit-Discipline:]`** Sloppy, undescribed, or bundled commits are strictly forbidden. Every commit must include the step identifier (`[RPN-STEP-NNN]`), the modified module name, and confirmation of passing tests.
* **`[Test-First-Protocol:]`** No library module may be marked complete without simultaneously defining test scenarios verifying edge cases and syntax errors.
* **`[Zero-Regression-Tolerance:]`** Introducing any change that breaks previously approved modules or invalidates existing proof derivations is unacceptable.
* **`[Self-Verification-Gate:]`** Before submitting a file for review, the author (human or AI) must verify: header and footer completeness, absence of standalone `def` functions, full static typing, and compliance with `PROJECT_TREE.md`.
* **`[Immutable-Fixed-Sections:]`** Any module marked as `HUMAN-VERIFIED` is frozen. Any modification requires creating a temporary draft copy (e.g., `<name>_v0_2_draft.py`) and obtaining explicit approval before replacing the canonical file.

---

## Block G3: Reistic Architecture and Layer Separation

* **`[Architecture-First:]`** Code implementation is permitted only after the formal specification of the given module is finalized.
* **`[Modular-Only:]`** All functions and procedures (`def`) must be implemented strictly as methods inside classes (`class`). Defining standalone functions outside classes is strictly forbidden.
* **`[HAL-Priority:]`** Strict layer separation (de Bruijn criterion): classes belonging to the syntactic proof kernel (`core/dictionary.py`, `categories.py`, `ast_nodes.py`, `parser.py`, `directives.py`) **must never import** the semantic evaluator (`oracle_l3.py`), the gate simulator (`gates_2x2.py`), or external I/O libraries (such as `YAML` parsers).
* **`[Dictionary-Driven-Logic:]`** Every symbol, variable, constant, and functor used in an RPN expression must be registered beforehand in the closed `SymbolDictionary` (optionally loaded from `.yaml` configuration files by an outer layer). Referencing any out-of-dictionary symbol immediately raises an exception.
* **`[Flow-And-Reasoning-Graphs:]`** The documentation of every module and every proof derivation must include an explicit **Data Flow Graph** and a **Reasoning Graph (in Mermaid syntax)** illustrating dependencies between classes, stack states, and premises.
* **`[Single-Source-of-Truth:]`** The directory layout is defined exclusively in `PROJECT_TREE.md`, and the symbol alphabet exclusively in `SymbolDictionary`.

---

## Block G4: Implementation Rigor and Parallel Documentation

* **`[One-File-Per-Step:]`** In a single step, we generate strictly one code module along with its documentation.
* **`[Strict-Typing:]`** All class attributes, method parameters, and return values must carry complete type annotations (`typing`).
* **`[Fail-Safe-Design:]`** The verifier kernel rejects every invalid step with a dedicated exception (`UnknownSymbolError`, `CategoryMismatchError`, `DirectiveViolationError`)—silent auto-fixing or intent guessing is prohibited.
* **`[No-Hardcode:]`** Ternary states are represented exclusively by the symbols `V`, `U`, `F`. Using floating-point numbers (`0.5`) or arithmetic operations (`1 - x`) is forbidden.
* **`[Entry-Point-Isolation:]`** Modules inside `core/` must not contain an `if __name__ == "__main__":` block. The sole executable entry point is `sandbox/run_benchmark.py`.
* **`[Dual-Layer-Documentation:]`** Comments and docstrings in `.py` files are written in Polish, while every module is accompanied in parallel by specification files `docs/<nn>_<name>_pl.md` and `docs/<nn>_<name>_en.md`.

<!-- End of CODING_STANDARDS_en.md -->
