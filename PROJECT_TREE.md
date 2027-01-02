---
position: 0150
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: PROJECT_TREE.md
Version: 1.0.1
Created: 2026-12-28
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# PROJECT_TREE.md — Directory Structure & Module Map

This file defines the canonical directory layout and module map for **`LMTRIV-RPN`** (`[Single-Source-of-Truth:]`).

```text
lmtriv-rpn/
├── README.md                        # Project overview, philosophical foundations & AGPL/CC-BY-SA policy
├── PROJECT_TREE.md                  # Canonical directory structure and module map (this file)
├── CODING_STANDARDS_pl.md           # Engineering, OOP, dictionary, and audit rules (Polish) [HUMAN-VERIFIED]
├── CODING_STANDARDS_en.md           # Engineering, OOP, dictionary, and audit rules (English) [HUMAN-VERIFIED]
├── AI_CONTEXT.md                    # Session checkpoint, system dataflow & audit onboarding (v1.0.0)
├── API_INDEX.md                     # Canonical registry of classes, methods, signatures & variables
├── TODO.md                          # Development & audit roadmap (Polish, Phase 0–D)
├── TODO.en.md                       # Development & audit roadmap (English, Phase 0–D)
├── pyproject.toml                   # PEP 621 package config, build & CLI console entrypoints  (lmtriv-rpn, lmtriv)
├── LICENSE                          # GNU Affero General Public License v3.0 (AGPL-3.0)
├── LICENSE-DOCS                     # Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)
│
├── config/                          # Declarative YAML dictionaries, axioms, and benchmark scenarios
│   ├── base_alphabet.yaml           # Primitive constants (V, U, F), functors, combinators & variables
│   ├── axioms_protothetic.yaml      # Initial axioms (A1–A4) and derived definitions (D1–D9) in RPN
│   └── axioms_ontology_mereo.yaml   # Ontology (ε, =) and Mereology (cz, ing, zw, Kl) schemas in RPN
│
├── core/                            # Zero-trust syntactic proof kernel (strictly class-based, zero I/O)
│   ├── __init__.py                  # Package marker
│   ├── exceptions.py                # Dedicated fail-safe exception hierarchy (LmtrivError, etc.)
│   ├── categories.py                # Layer I: Ajdukiewicz semantic categories ('s', 'n', functor fractions)
│   ├── dictionary.py                # Layer I: Closed SymbolDictionary & immutable SymbolEntry records
│   ├── orchestrator.py              # Session coordinator (LmtrivOrchestrator & SessionSnapshot)
│   ├── ast_nodes.py                 # Layer I/II: Inscriptional AST nodes & alpha-ops
│   ├── stack_ops.py                 # Layer I: RpnStackCombinators (DUP, SWAP, OVER, ROT, DROP)
│   ├── quantifier_ops.py            # Layer I: RpnQuantifierBinder (@var Π)
│   ├── parser.py                    # Layer I: Deterministic RPN stream -> AST parser
│   ├── notebook.py                  # Layer III: Immutable ProofNotebook & ThesisEntry register
│   ├── directives_core.py           # Layer III: Leśniewski's deductive rules (Det, Sub, Dis)
│   ├── directive_def.py             # Layer III: Definitional directive (Def) & functor registration
│   ├── directive_ext.py             # Layer III: Extensionality directive (Ext) lifting E to functors
│   ├── gates_2x2.py                 # Layer II/HAL: 16 Leśniewski 2x2 dot gates over {V, U, F}
│   └── oracle_l3.py                 # Layer II/Audit: Independent ternary truth-table evaluator (regression only)
│
├── cli/                             # Terminal entry-point layer ([Entry-Point-Isolation:])
│   ├── __init__.py                  # Package marker
│   └── lmtriv_rpn.py                # LmtrivCliRunner (__main__, v0.2.0: exposed as 'lmtriv-rpn', 'lmtriv', flags '-b', '-p')
│
├── sandbox/                         # Outer I/O adapters and integration benchmarks
│   ├── __init__.py                  # Package marker
│   ├── yaml_loader.py               # Outer-layer YAML reader populating SymbolDictionary (zero core I/O)
│   ├── axiom_loader.py              # YamlAxiomLoader reading YAML axioms & definitions into ProofNotebook
│   └── benchmark_runner.py          # LmtrivBenchmarkRunner (automated Protothetic & 16 dot gates benchmarks)
│
├── tests/                           # Class-based unittest regression suites ([Test-First-Protocol:])
│   ├── __init__.py                  # Package marker
│   ├── test_phase1_envelope.py      # Phase 1 tests (categories, closed dictionary, CLI & YAML loader, orchestrator)
│   ├── test_phase2_parser.py        # Phase 2 tests (AST, combinators, quantifier, alpha-ops)
│   ├── test_phase3_directives.py    # Phase 3 tests (ProofNotebook & 5 directives: Det, Sub, Dis, Def, Ext)
│   ├── test_phase4_semantics.py     # Phase 4 tests (16 dot gates [2x2], S_int interference & no-hardcode guard)
│   └── test_phase5_axioms.py        # Phase 5 tests (full Protothetic D1-D9, Ontology & Mereology YAML suites)
│
└── docs/                            # Bilingual MkDocs specifications & Mermaid graphs (_pl.md / _en.md)
    ├── ARCHITECTURAL_MANIFESTO.pl.md # Processual reism, {V, U, F}, Haar/Gabor wavelets & SWAP (Polish)
    ├── ARCHITECTURAL_MANIFESTO.en.md # Processual reism, {V, U, F}, Haar/Gabor wavelets & SWAP (English)
    ├── USER_GUIDE.pl.md             # CLI usage, YAML scenario authoring & negative verification (Polish)
    ├── USER_GUIDE.en.md             # CLI usage, YAML scenario authoring & negative verification (English)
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
    ├── 07_test_phase1_en.md         # Specification of tests/test_phase1_envelope.py (English)
    ├── 08_ast_nodes.pl.md           # Specification of core/ast_nodes.py (Polish)
    ├── 08_ast_nodes.en.md           # Specification of core/ast_nodes.py (English)
    ├── 09_parser.pl.md              # Specification of core/parser.py & helpers (Polish)
    ├── 09_parser.en.md              # Specification of core/parser.py & helpers (English)
    ├── 10_test_phase2.pl.md         # Specification of tests/test_phase2_parser.py (Polish)
    ├── 10_test_phase2.en.md         # Specification of tests/test_phase2_parser.py (English)
    ├── 11_notebook.pl.md            # Specification of core/notebook.py (Polish)
    ├── 11_notebook.en.md            # Specification of core/notebook.py (English)
    ├── 12_directives.pl.md          # Specification of core/directives_*.py (Polish)
    ├── 12_directives.en.md          # Specification of core/directives_*.py (English)
    ├── 13_test_phase3.pl.md         # Specification of tests/test_phase3_directives.py (Polish)
    ├── 13_test_phase3.en.md         # Specification of tests/test_phase3_directives.py (English)
    ├── 14_gates_2x2.pl.md           # Specification of core/gates_2x2.py (Polish)
    ├── 14_gates_2x2.en.md           # Specification of core/gates_2x2.py (English)
    ├── 15_oracle_l3.pl.md           # Specification of core/oracle_l3.py (Polish)
    ├── 15_oracle_l3.en.md           # Specification of core/oracle_l3.py (English)
    ├── 16_test_phase4.pl.md         # Specification of tests/test_phase4_semantics.py (Polish)
    ├── 16_test_phase4.en.md         # Specification of tests/test_phase4_semantics.py (English)
    ├── 17_benchmark_runner.pl.md    # Specification of sandbox/benchmark_runner.py (Polish)
    ├── 17_benchmark_runner.en.md    # Specification of sandbox/benchmark_runner.py (English)
    ├── 18_axiom_loader.pl.md        # Specification of sandbox/axiom_loader.py (Polish)
    ├── 18_axiom_loader.en.md        # Specification of sandbox/axiom_loader.py (English)
    ├── 19_test_phase5.pl.md         # Specification of tests/test_phase5_axioms.py (Polish)
    └── 19_test_phase5.en.md         # Specification of tests/test_phase5_axioms.py (English)


    
```

---

## Layer Isolation & Data Flow Graph (`[HAL-Priority:]`, `[Flow-And-Reasoning-Graphs:]`)

```mermaid

flowchart TD
    CFG_ALPHA["config/base_alphabet.yaml"] --> YLOAD["sandbox/yaml_loader.py<br/>(YamlConfigLoader)"]
    YLOAD --> DICT["core/dictionary.py<br/>(Closed SymbolDictionary)"]
    CAT["core/categories.py<br/>(AjdukiewiczCategory)"] --> DICT
    EXC["core/exceptions.py<br/>(LmtrivError Hierarchy)"] --> DICT

    DICT --> ORCH["core/orchestrator.py<br/>(LmtrivOrchestrator)"]
    DICT ----> PARSER["core/parser.py<br/>(RpnParser + stack_ops + quantifier_ops)"]

    CLI["cli/lmtriv_rpn.py<br/>(lmtriv -c / -i / -b / -p)"] --> ORCH
    CLI -- "-b" --> BENCH["sandbox/benchmark_runner.py<br/>(LmtrivBenchmarkRunner)"]
    CLI -- "-p" --> ALOAD["sandbox/axiom_loader.py<br/>(YamlAxiomLoader)"]
    CFG_AX["config/axioms_*.yaml<br/>(Protothetic, Ontology, Mereology)"] --> ALOAD

    ALOAD --> PARSER
    PARSER --> AST["core/ast_nodes.py<br/>(AtomNode, AppNode, ForallNode)"]
    AST --> DIR["core/directives_*.py<br/>(Det, Sub, Dis, Def, Ext)"]
    DIR -. "Def registers functor" .-> DICT
    GATES["core/gates_2x2.py<br/>(16 Dot Gates [2x2])"] --> ORACLE
    DIR -- "Validates category 's'" --> NB["core/notebook.py<br/>(Immutable ProofNotebook)"]

    NB -- "Regression audit only" --> ORACLE["core/oracle_l3.py<br/>(TernaryOracleL3: {V, U, F})"]

```

<!-- End of PROJECT_TREE.md -->
