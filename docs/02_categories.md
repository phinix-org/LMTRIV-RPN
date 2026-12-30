---
position: 0220
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 02_categories_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/categories.py` — Kategorie Semantyczne Ajdukiewicza

Moduł implementuje Warstwę I (gramatykę kategorialną Kazimierza Ajdukiewicza) jako niemutowalną strukturę danych **`AjdukiewiczCategory`**. Chroni jądro przed paradoksem Curry'ego (kombinatorem punktu stałego `Y`) oraz mieszaniem konkretów (`n`) ze zdaniami (`s`).

---

## Graf Przepływu Danych i Redukcji (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    STR["Notacja YAML / Tekst<br/>np. 's/(n,n)'"] --> PARSE["AjdukiewiczCategory.from_notation()"]
    PARSE --> CAT["Instancja AjdukiewiczCategory<br/>result='s', args=('n','n')"]
    STACK["Argumenty ze stosu RPN<br/>(n, n)"] --> APPLY["cat.apply(given_args)"]
    CAT --> APPLY
    APPLY -- "Zgodne" --> RES["Wynik redukcji: 's'"]
    APPLY -- "Niezgodne" --> ERR["CategoryMismatchError"]
```

---

## Opis Klasy i Metod (`AjdukiewiczCategory`)

* **Atrybuty niemutowalne (`frozen=True`):**
  * `result: Optional[AjdukiewiczCategory]` — kategoria wynikowa funktora (lub `None` dla atomów),
  * `args: Tuple[AjdukiewiczCategory, ...]` — krotka kategorii oczekiwanych argumentów,
  * `atom: str` — symbol kategorii podstawowej (`'s'` dla zdań, `'n'` dla nazw/konkretów).
* **Metody fabrykujące i parser:**
  * `sentence() -> AjdukiewiczCategory`: zwraca atomową kategorię zdaniową `s`.
  * `name() -> AjdukiewiczCategory`: zwraca atomową kategorię nazwową `n`.
  * `functor(result, args) -> AjdukiewiczCategory`: buduje kategorię funktorową `result/(args)`.
  * `from_notation(notation: str) -> AjdukiewiczCategory`: parsuje łańcuchy z plików YAML (np. `'s'`, `'n'`, `'s/s'`, `'s/(s,s)'`, `'s/(n,n)'`, `'n/n'`).
* **Metody redukcyjne:**
  * `is_atomic() -> bool` oraz `arity() -> int`: weryfikacja typu i arności na stosie.
  * `apply(given_args) -> AjdukiewiczCategory`: weryfikuje zgodność typów ze szczytu stosu RPN i zwraca zredukowany ułamek lub rzuca `CategoryMismatchError`.

<!-- End of 02_categories_pl.md -->
