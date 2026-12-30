---
position: 0240
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 04_yaml_loader_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/yaml_loader.py` — External YAML Configuration Loader

This module implements the **`[HAL-Priority:]`** directive (isolating filesystem I/O from the trusted `core/` kernel). The **`YamlConfigLoader`** class reads `config/base_alphabet.yaml` and populates a `SymbolDictionary` instance without requiring any third-party packages (`PyYAML`).

---

## Data Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    FILE["config/base_alphabet.yaml"] --> LOADER["YamlConfigLoader.load_into()"]
    LOADER --> PARSE["_parse_alphabet_yaml()"]
    PARSE --> CAT["AjdukiewiczCategory.from_notation()"]
    CAT --> DICT["SymbolDictionary.register()"]
    LOADER -- "Missing file / YAML error" --> ERR["LmtrivError"]
```

---

## Class & Method Reference (`YamlConfigLoader`)

* **Class Constant `SECTION_ROLES`**: Maps YAML section names (`constants`, `primitive_functors`, `combinators`, `quantifiers`, `variables`) to their corresponding `SymbolRole` enum values.
* **`__init__(config_path: Path) -> None`**: Stores the path to the YAML configuration file.
* **`load_into(dictionary: SymbolDictionary) -> SymbolDictionary`**: Validates file existence, parses sections, and registers every entry into `SymbolDictionary`.
* **`_parse_alphabet_yaml(lines: List[str])`**: Deterministic single-pass parser for the configuration YAML subset supporting `#` comments, item lists, and quoted values—ensuring zero third-party Python dependencies.

<!-- End of 04_yaml_loader_en.md -->

