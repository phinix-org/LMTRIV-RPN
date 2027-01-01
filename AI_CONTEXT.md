---
position: 0120
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: AI_CONTEXT.md
Version: 1.0.0
Created: 2026-12-29
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# AI_CONTEXT.md — Session Checkpoint & System Dataflow

Current stage: **Milestone v0.2.0 Complete — Ready for Independent Code Audit & Comment Translation** (`[RPN-STEP-122]`).

---

## 1. End-to-End System Dataflow (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CFG["config/base_alphabet.yaml"] --> YLOAD["sandbox/yaml_loader.py<br/>(YamlConfigLoader)"]
    YLOAD --> DICT["core/dictionary.py<br/>(Closed SymbolDictionary)"]
    DICT --> ORCH["core/orchestrator.py<br/>(LmtrivOrchestrator)"]

    CLI["cli/lmtriv_rpn.py<br/>(lmtriv -c / -i / -b / -p)"] --> ORCH
    CLI -- "-p <scenario.yaml>" --> ALOAD["sandbox/axiom_loader.py<br/>(YamlAxiomLoader)"]
    CLI -- "-b" --> BENCH["sandbox/benchmark_runner.py<br/>(LmtrivBenchmarkRunner)"]

    SCEN["config/axioms_*.yaml<br/>(axioms, definitions, steps)"] --> ALOAD
    ALOAD --> PARSER["core/parser.py<br/>(RpnParser + stack_ops + quantifier_ops)"]
    DICT --> PARSER
    PARSER --> AST["core/ast_nodes.py<br/>(AtomNode, AppNode, ForallNode)"]

    AST --> DIR["core/directives_*.py<br/>(Det, Sub, Dis, Def, Ext)"]
    DIR -- "Def registers functor" --> DICT
    DIR -- "Validates category 's'" --> NB["core/notebook.py<br/>(Immutable ProofNotebook)"]

    NB -- "Regression audit only" --> ORACLE["core/oracle_l3.py<br/>(TernaryOracleL3: {V, U, F})"]
    GATES["core/gates_2x2.py<br/>(16 Dot Gates [2x2])"] --> ORACLE
```

---

## 2. Canonical References & Entry Points

* **API & Variable Dictionary:** See `API_INDEX.md` (`v0.1.0`) for exact class signatures, methods, and canonical variable names.
* **Directory Map:** See `PROJECT_TREE.md` (`v0.9.0`) for all 18 Python modules, 3 YAML configurations, and 19 bilingual documentation pairs.
* **Test Suite:** `python3 -m unittest discover -s tests -p "test_*.py" -v` (16 unit tests across `test_phase1`–`test_phase5`, status: `OK`).
* **Public Repositories:** [GitLab](https://stn.pl "GitLab LMTRIV-RPN"), [GitHub](https://github.com "GitHub LMTRIV-RPN"), [MkDocs](https://phinix.org "MkDocs LMTRIV-RPN").

---

## 3. Onboarding Protocol for Independent Audit Session

1. **Cross-Audit Against `API_INDEX.md`:** Verify every class, method signature, and variable name across `core/`, `sandbox/`, `cli/`, and `tests/`.
2. **Translate Code Comments & Docstrings:** Translate all Polish inline comments, docstrings, and user-facing messages into precise technical English while preserving `CODING_STANDARDS` headers.
3. **Hardening Negative Verification (`v0.3.0`):** Ensure malformed YAML scenarios or invalid deduction steps return structured negative verification reports instead of raw Python tracebacks.
4. **Open Deductive Tree Enforcement (`v0.3.0`):** Enforce that new theorems derive strictly from the verified `ProofNotebook` dependency graph.

<!-- End of AI_CONTEXT.md -->
