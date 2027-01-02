---
position: 0500
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: TODO.en.md
Version: 0.1.0
Created: 2027-01-01
Last Modified: 2027-01-01
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# TODO.en.md — Development & Audit Roadmap for `LMTRIV-RPN`

Planned work packages following the **`v0.2.0`** milestone (`16/16` unit tests `OK`, full Protothetic, Ontology, and Mereology YAML suites, and `lmtriv -p` CLI execution).

---

## Phase A — Independent Audit, Translation & Archival Release (Priority 1 — Next Session)

1. **Cross-Verification of `API_INDEX.md` Against Source Code:**
   * Audit all 18 Python modules (`core/`, `sandbox/`, `cli/`, `tests/`) to ensure 100% alignment of class names, method signatures, types, and variable names with `API_INDEX.md`.
2. **Translation of Code Comments, Docstrings & Messages into English:**
   * Translate all Polish inline comments, docstrings, and diagnostic messages into precise technical English (while preserving bilingual `.pl.md` / `.en.md` documentation), performing a line-by-line review of the entire codebase.
3. **Theoretical Overview & Zenodo Archival Metadata:**
   * Include a concise theoretical primer (reism, Ajdukiewicz categories, `[2 × 2]` dot notation, ternary wave logic `V, U, F`) in GitLab and GitHub repositories.
   * Prepare `CITATION.cff` and `.zenodo.json` metadata for publication under [The Scottish Club / Klub Szkocki](https://zenodo.org "Zenodo Scottish Club").

---

## Phase B — Negative Verification Hardening & Open Deductive Tree (`v0.3.0`)

1. **Structured Negative Verification (Zero Raw Python Tracebacks):**
   * Catch all malformed YAML errors, missing keys (`KeyError`), invalid indices (`ValueError`), and directive violations inside `YamlAxiomLoader` and `LmtrivCliRunner`—returning a structured negative verification report (`[LMTRIV-REJECTED]`) with exit code `1` instead of raw stack traces.
2. **Open Deductive Tree Enforcement (DAG Audit):**
   * Extend `ThesisEntry` and `ProofNotebook` with explicit Directed Acyclic Graph (DAG) dependency tracking and a `strict_deductive_mode` flag that locks arbitrary axiom insertion after session initialization, ensuring every new theorem derives strictly from verified theses and registered definitions.

---

## Phase C — Interactive `SST-RPN` Debugger (*Screen Scroll Tracer*) (`v0.3.5`)

1. **Inspired by the Classic DOS `SST` (*Screen Scroll Tracer*) Debugger:**
   * Implement `sandbox/sst_tracer.py` (`lmtriv --trace <scenario.yaml>`) supporting `Step-Into` (token-by-token RPN stack execution) and `Step-Over` (step-by-step directive execution: `Sub`/`Det`/`Dis`/`Def`/`Ext`).
   * Four-pane scrolling inspection view:
     1. **RPN Instruction / Proof Step Tape** (highlighting the active token),
     2. **Live Stack Register** (current `stack` contents annotated with Ajdukiewicz categories),
     3. **Proof Notebook View (`ProofNotebook`)** and active substitution bindings,
     4. **Dictionary Inspector (`SymbolDictionary`)** for the currently evaluated token.

---

## Phase D — Zero-Dependency HTTP/JSON API & Visualizations (`v0.4.0`)

1. **Standard-Library HTTP/JSON Server (`sandbox/api_server.py`):**
   * Built strictly on Python's standard library (`http.server` + `json`), exposing `/inspect`, `/parse`, `/prove`, and `/gates2x2` endpoints for interactive MkDocs visualizations and external research tools.

<!-- End of TODO.en.md -->
