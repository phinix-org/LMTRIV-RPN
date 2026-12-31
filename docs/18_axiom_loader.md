---
position: 0380
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN
Path: docs/
File: 18_axiom_loader.pl.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/axiom_loader.py` — Zewnętrzny Loader Baz Aksjomatów YAML

Moduł zewnętrznej warstwy wejścia-wyjścia (`[HAL-Priority:]`), który wczytuje deklaratywne scenariusze aksjomatów i definicji (`config/axioms_protothetic.yaml`, `config/axioms_ontology_mereo.yaml`) bezpośrednio do [ProofNotebook](11_notebook.md) z wykorzystaniem [LesniewskiCoreDirectives](12_directives.md) oraz zamkniętego rejestru [SymbolDictionary](03_dictionary.md).

---

## Graf Przepływu Danych (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    YAML["config/axioms_*.yaml<br/>(Sekcje axioms i definitions)"] --> LOADER["YamlAxiomLoader.load_into()"]
    LOADER --> PARSE["_parse_items()"]
    PARSE -- "axioms" --> CORE["LesniewskiCoreDirectives.assert_axiom()"]
    PARSE -- "definitions" --> DEF["LesniewskiDefDirective.apply_def()"]
    CORE --> NOTEBOOK["ProofNotebook<br/>(Zeszyt zweryfikowanych tez)"]
    DEF --> NOTEBOOK
```

---

## Opis Klasy i Metod (`YamlAxiomLoader`)

* **`__init__(yaml_path: Path)`**: Zapamiętuje ścieżkę do deklaratywnego pliku YAML zawierającego aksjomaty i definicje.
* **`load_into(dictionary: SymbolDictionary, notebook: ProofNotebook) -> int`**: Weryfikuje istnienie pliku, parsuje kolejne wpisy i dodaje je do Zeszytu Tez, zwracając liczbę załadowanych pozycji.
* **`_parse_items(lines: List[str])`**: Deterministyczny parser sekcji `axioms:` i `definitions:` działający bez zewnętrznych bibliotek.

<!-- End of 18_axiom_loader.pl.md -->
