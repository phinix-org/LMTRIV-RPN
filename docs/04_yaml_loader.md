---
position: 0240
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 04_yaml_loader_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/yaml_loader.py` — Zewnętrzny Loader Konfiguracji YAML

Moduł realizuje dyrektywę **`[HAL-Priority:]`** (izolacja operacji dyskowych I/O od zaufanego jądra `core/`). Klasa **`YamlConfigLoader`** wczytuje deklaratywny plik `config/base_alphabet.yaml` i zasila instancję `SymbolDictionary` bez wymagania jakichkolwiek zewnętrznych bibliotek (`PyYAML`).

---

## Graf Przepływu Danych (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    FILE["config/base_alphabet.yaml"] --> LOADER["YamlConfigLoader.load_into()"]
    LOADER --> PARSE["_parse_alphabet_yaml()"]
    PARSE --> CAT["AjdukiewiczCategory.from_notation()"]
    CAT --> DICT["SymbolDictionary.register()"]
    LOADER -- "Brak pliku / błąd YAML" --> ERR["LmtrivError"]
```

---

## Opis Klasy i Metod (`YamlConfigLoader`)

* **Stała klasowa `SECTION_ROLES`**: Mapuje nazwy sekcji YAML (`constants`, `primitive_functors`, `combinators`, `quantifiers`, `variables`) na odpowiednie role z wyliczenia `SymbolRole`.
* **`__init__(config_path: Path) -> None`**: Zapamiętuje ścieżkę do pliku konfiguracyjnego.
* **`load_into(dictionary: SymbolDictionary) -> SymbolDictionary`**: Weryfikuje istnienie pliku, parsuje sekcje i rejestruje każdy wpis w słowniku `SymbolDictionary`.
* **`_parse_alphabet_yaml(lines: List[str])`**: Deterministyczny, jednoprzebiegowy parser podzbioru YAML obsługujący komentarze `#`, sekcje list i wartości w cudzysłowach — gwarantuje zerową zależność od zewnętrznych pakietów Pythona.

<!-- End of 04_yaml_loader_pl.md -->

