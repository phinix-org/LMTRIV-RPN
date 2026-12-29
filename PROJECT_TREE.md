<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: PROJECT_TREE.md
Version: 0.2.0
Created: 2026-12-28
Last Modified: 2026-12-29
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# LMTRIV-RPN — Project Directory Tree

This file defines the canonical directory layout and module map for the **`LMTRIV-RPN`** repository (`[Single-Source-of-Truth:]`).

```text
lmtriv-rpn/
├── README.md                        # Main repository documentation (English) [HUMAN-VERIFIED]
├── README_pl.md                     # Main repository documentation (Polish) [HUMAN-VERIFIED]
├── PROJECT_TREE.md                  # Canonical directory structure and module map (this file)
├── CODING_STANDARDS_pl.md           # Engineering, OOP, dictionary, and audit rules (Polish) [HUMAN-VERIFIED]
├── CODING_STANDARDS_en.md           # Engineering, OOP, dictionary, and audit rules (English)
├── LICENSE                          # GNU Affero General Public License v3.0 (AGPL-3.0)
├── LICENSE-DOCS                     # Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)
│
├── config/                          # Declarative YAML dictionaries, axioms, and benchmark scenarios
│   ├── base_alphabet.yaml           # Primitive constants (V, U, F), functors (E, Π, B_V, S_int) & categories
│   ├── axioms_protothetic.yaml      # Initial axioms (A1–A4) and derived definitions (D1–D9)
│   └── axioms_ontology_mereo.yaml   # Ontology (ε, =) and Mereology (cz, ing, zw, Kl) schemas
│
├── core/                            # Zero-trust syntactic proof kernel (strictly class-based, no loose defs)
│   ├── __init__.py                  # Explicit package exports
│   ├── exceptions.py                # Dedicated fail-safe exception hierarchy (UnknownSymbolError, etc.)
│   ├── categories.py                # Layer I: Ajdukiewicz semantic categories ('s', 'n', functor fractions)
│   ├── dictionary.py                # Layer I: Closed SymbolDictionary & immutable SymbolEntry records
│   ├── ast_nodes.py                 # Layer I/II: Inscriptional AST nodes (Atom, App, Forall) & alpha-ops
│   ├── parser.py                    # Layer I: Deterministic RPN stream -> AST parser with stack type checking
│   ├── directives.py                # Layer III: Leśniewski's 5 directives (Det, Sub, Dis, Def, Ext) & Notebook
│   ├── gates_2x2.py                 # Layer II/HAL: 16 Leśniewski 2x2 dot gates over ternary signals {V, U, F}
│   └── oracle_l3.py                 # Layer II/Audit: Independent ternary truth-table evaluator (regression only)
│
├── docs/                            # Bilingual module specifications & Mermaid graphs (_pl.md / _en.md)
│   ├── 01_exceptions_pl.md          # Specification of core/exceptions.py (Polish)
│   ├── 01_exceptions_en.md          # Specification of core/exceptions.py (English)
│   ├── 02_categories_pl.md          # Specification of core/categories.py (Polish)
│   ├── 02_categories_en.md          # Specification of core/categories.py (English)
│   ├── 03_dictionary_pl.md          # Specification of core/dictionary.py (Polish)
│   ├── 03_dictionary_en.md          # Specification of core/dictionary.py (English)
│   └── ...                          # Parallel _pl.md and _en.md specifications for every module
│
└── sandbox/                         # Outer I/O layer and executable entry points (__main__)
    ├── __init__.py                  # Package marker
    ├── yaml_loader.py               # Outer-layer YAML reader populating SymbolDictionary (keeps core I/O-free)
    └── run_benchmark.py             # Sole executable entry point (__main__) running proofs & tests
```

---

## Layer Isolation & Data Flow Graph (`[HAL-Priority:]`, `[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    YAML["config/*.yaml<br/>(Declarative Lexicon & Axioms)"] --> LOADER["sandbox/yaml_loader.py<br/>(Outer I/O Layer)"]
    LOADER --> DICT["core/dictionary.py<br/>(Closed SymbolDictionary)"]
    CAT["core/categories.py<br/>(Ajdukiewicz Fractions)"] --> DICT
    DICT --> PARSER["core/parser.py<br/>(RPN -> AST Validator)"]
    AST["core/ast_nodes.py<br/>(Immutable AST & Alpha-Ops)"] --> PARSER
    PARSER --> KERNEL["core/directives.py<br/>(5 Directives & Notebook)"]
    KERNEL -. "Audit / Regression Only" .-> ORACLE["core/oracle_l3.py & gates_2x2.py<br/>(Ternary Semantics & 2x2 Gates)"]
```

1. **Zero I/O in `core/`:** `yaml_loader.py` lives strictly in `sandbox/` so `core/` remains 100% free of external dependencies (`PyYAML`).
2. **De Bruijn Isolation:** `core/directives.py` never imports `oracle_l3.py` or `gates_2x2.py`.

<!-- End of PROJECT_TREE.md -->
