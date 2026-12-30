---
position: 0230
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 03_dictionary_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/dictionary.py` — Zamknięty Słownik Symboli

Moduł realizuje dyrektywę **`[Dictionary-Driven-Logic:]`** oraz **`[Single-Source-of-Truth:]`**. Żaden symbol, zmienna, kombinator ani funktor nie może zostać użyty w wyrażeniu RPN, jeśli nie został uprzednio jawnie zarejestrowany w **`SymbolDictionary`**.

---

## Graf Przepływu Danych (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    YAML["config/base_alphabet.yaml"] --> LOADER["YamlConfigLoader"]
    DEF["Dyrektywa Definicyjna (Def)"] --> DICT["SymbolDictionary"]
    LOADER -- "register()" --> DICT
    DICT -- "get(token)" --> PARSER["RpnParser"]
    DICT -- "Brak tokenu" --> ERR1["UnknownSymbolError"]
    DICT -- "Duplikat tokenu" --> ERR2["SymbolAlreadyExistsError"]
```

---

## Opis Klas i Metod

* **`SymbolRole(Enum)`**: Klasyfikuje rolę syntaktyczną inskrypcji:
  * `CONSTANT` — stałe trynarne (`V`, `U`, `F`) lub stałe nazwowe,
  * `VARIABLE` — jawnie zadeklarowane zmienne (np. `p`, `q`, `r`, `A`, `b`),
  * `PRIMITIVE_FUNCTOR` — pierwotne funktory (`E`, `B_V`, `S_int`, `ε`, `cz`),
  * `DEFINED_FUNCTOR` — makroinstrukcje zarejestrowane przez dyrektywę `Def` (`N`, `K`, `A`, `C_imp`, `=`, `ing`),
  * `COMBINATOR` — lokalne operacje stosowe (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`),
  * `QUANTIFIER` — kwantyfikator ogólny `Π` (z wiązaniem `@x`).
* **`SymbolEntry`**: Niemutowalny rekord (`frozen=True`) przechowujący `token`, `role`, `category` (`Optional[AjdukiewiczCategory]`), `definition` (krotkę tokenów dla `DEFINED_FUNCTOR`) oraz `description`.
* **`SymbolDictionary`**:
  * `register(...) -> SymbolEntry`: dodaje nową inskrypcję; blokuje nadpisywanie istniejących wpisów wyjątkiem `SymbolAlreadyExistsError`.
  * `get(token: str) -> SymbolEntry`: zwraca wpis lub rzuca `UnknownSymbolError`.
  * `contains(token: str) -> bool`, `list_by_role(role: SymbolRole) -> List[SymbolEntry]`, `total_count() -> int`: metody inspekcyjne dla parsera, orkiestratora i generatora raportów.

<!-- End of 03_dictionary_pl.md -->

