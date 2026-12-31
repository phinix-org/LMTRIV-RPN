---
position: 0380
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN
Path: docs/
File: 18_axiom_loader.en.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/axiom_loader.py` — External YAML Axiom Loader

This outer I/O module (`[HAL-Priority:]`) reads declarative axiom and definition suites (`config/axioms_protothetic.yaml`, `config/axioms_ontology_mereo.yaml`) directly into [ProofNotebook](11_notebook.md) via [LesniewskiCoreDirectives](12_directives.md) and the closed symbol registry [SymbolDictionary](03_dictionary.md).

---

## Data Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    YAML["config/axioms_*.yaml<br/>(axioms & definitions sections)"] --> LOADER["YamlAxiomLoader.load_into()"]
    LOADER --> PARSE["_parse_items()"]
    PARSE -- "axioms" --> CORE["LesniewskiCoreDirectives.assert_axiom()"]
    PARSE -- "definitions" --> DEF["LesniewskiDefDirective.apply_def()"]
    CORE --> NOTEBOOK["ProofNotebook<br/>(Verified thesis register)"]
    DEF --> NOTEBOOK
```

---

## Class & Method Reference (`YamlAxiomLoader`)

* **`__init__(yaml_path: Path)`**: Stores the path to the declarative YAML file containing axioms and definitions.
* **`load_into(dictionary: SymbolDictionary, notebook: ProofNotebook) -> int`**: Validates file existence, parses entries, appends them to the Proof Notebook, and returns the total number of loaded items.
* **`_parse_items(lines: List[str])`**: Deterministic parser for `axioms:` and `definitions:` sections requiring zero third-party dependencies.

<!-- End of 18_axiom_loader.en.md -->
