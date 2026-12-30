---
position: 0150
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: PROJECT_TREE.md
Version: 0.3.0
Created: 2026-12-28
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# PROJECT_TREE.md — Directory Structure & Module Map

This file defines the canonical directory layout and module map for **`LMTRIV-RPN`** (`[Single-Source-of-Truth:]`).

```text
lmtriv-rpn/
├── README.md                        # Main repository documentation (English) [HUMAN-VERIFIED]
├── README_pl.md                     # Main repository documentation (Polish) [HUMAN-VERIFIED]
├── PROJECT_TREE.md                  # Canonical directory structure and module map (this file)
├── CODING_STANDARDS_pl.md           # Engineering, OOP, dictionary, and audit rules (Polish) [HUMAN-VERIFIED]
├── CODING_STANDARDS_en.md           # Engineering, OOP, dictionary, and audit rules (English) [HUMAN-VERIFIED]
├── AI_CONTEXT.md                    # Session context checkpoint & public API surface map
├── pyproject.toml                   # Package config & CLI entry points (lmtriv-rpn, lmtriv)
├── LICENSE                          # GNU Affero General Public License v3.0 (AGPL-3.0)
├── LICENSE-DOCS                     # Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)
│
├── config/                          # Declarative YAML dictionaries, axioms, and benchmark scenarios
│   ├── base_alphabet.yaml           # Primitive constants (V, U, F), functors, combinators & variables
│   ├── axioms_protothetic.yaml      # [PLANNED] Initial axioms (A1–A4) and derived definitions (D1–D9)
│   └── axioms_ontology_mereo.yaml   # [PLANNED] Ontology (ε, =) and Mereology (cz, ing, zw, Kl) schemas
│
├── core/                            # Zero-trust syntactic proof kernel (strictly class-based, zero I/O)
│   ├── __init__.py                  # Package marker
│   ├── exceptions.py                # Dedicated fail-safe exception hierarchy (LmtrivError, etc.)
│   ├── categories.py                # Layer I: Ajdukiewicz semantic categories ('s', 'n', functor fractions)
│   ├── dictionary.py                # Layer I: Closed SymbolDictionary & immutable SymbolEntry records
│   ├── orchestrator.py              # Session coordinator (LmtrivOrchestrator & SessionSnapshot)
│   ├── ast_nodes.py                 # [PLANNED] Layer I/II: Inscriptional AST nodes & alpha-ops
│   ├── parser.py                    # [PLANNED] Layer I: Deterministic RPN stream -> AST parser
│   ├── directives.py                # [PLANNED] Layer III: Leśniewski's 5 directives & Notebook
│   ├── gates_2x2.py                 # [PLANNED] Layer II/HAL: 16 Leśniewski 2x2 dot gates over {V, U, F}
│   └── oracle_l3.py                 # [PLANNED] Layer II/Audit: Independent ternary evaluator (regression only)
│
├── cli/                             # Terminal entry-point layer ([Entry-Point-Isolation:])
│   ├── __init__.py                  # Package marker
│   └── lmtriv_rpn.py                # LmtrivCliRunner (__main__, exposed as 'lmtriv-rpn' & 'lmtriv')
│
├── sandbox/                         # Outer I/O adapters and integration benchmarks
│   ├── __init__.py                  # Package marker
│   └── yaml_loader.py               # Outer-layer YAML reader populating SymbolDictionary (zero core I/O)
│
├── tests/                           # Class-based unittest regression suites ([Test-First-Protocol:])
│   ├── __init__.py                  # Package marker
│   └── test_phase1_envelope.py      # Phase 1 tests (categories, dictionary, YAML loader, orchestrator, CLI)
│
└── docs/                            # Bilingual MkDocs specifications & Mermaid graphs (_pl.md / _en.md)
    ├── 01_exceptions_pl.md          # Specification of core/exceptions.py (Polish)
    ├── 01_exceptions_en.md          # Specification of core/exceptions.py (English)
    ├── 02_categories_pl.md          # Specification of core/categories.py (Polish)
    ├── 02_categories_en.md          # Specification of core/categories.py (English)
    ├── 03_dictionary_pl.md          # Specification of core/dictionary.py (Polish)
    ├── 03_dictionary_en.md          # Specification of core/dictionary.py (English)
    ├── 04_yaml_loader_pl.md         # Specification of sandbox/yaml_loader.py (Polish)
    ├── 04_yaml_loader_en.md         # Specification of sandbox/yaml_loader.py (English)
    ├── 05_orchestrator_pl.md        # Specification of core/orchestrator.py (Polish)
    ├── 05_orchestrator_en.md        # Specification of core/orchestrator.py (English)
    ├── 06_cli_lmtriv_rpn_pl.md      # Specification of cli/lmtriv_rpn.py (Polish)
    ├── 06_cli_lmtriv_rpn_en.md      # Specification of cli/lmtriv_rpn.py (English)
    ├── 07_test_phase1_pl.md         # Specification of tests/test_phase1_envelope.py (Polish)
    └── 07_test_phase1_en.md         # Specification of tests/test_phase1_envelope.py (English)
```

---

## Layer Isolation & Data Flow Graph (`[HAL-Priority:]`, `[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CLI["cli/lmtriv_rpn.py<br/>(lmtriv-rpn / lmtriv)"] --> LOADER["sandbox/yaml_loader.py<br/>(YamlConfigLoader)"]
    YAML["config/base_alphabet.yaml"] --> LOADER
    LOADER --> DICT["core/dictionary.py<br/>(SymbolDictionary)"]
    CAT["core/categories.py<br/>(AjdukiewiczCategory)"] --> DICT
    DICT --> ORCH["core/orchestrator.py<br/>(LmtrivOrchestrator)"]
    ORCH --> PARSER["core/parser.py [PLANNED]"]
    PARSER --> KERNEL["core/directives.py [PLANNED]"]
```

<!-- End of PROJECT_TREE.md -->
