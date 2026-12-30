---
position: 0310
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 11_notebook.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/notebook.py` — Zeszyt Tez (`ProofNotebook`)

Moduł implementuje niemutowalny rejestr udowodnionych tez (**Zeszyt Leśniewskiego**), do którego trafiają wyłącznie zweryfikowane drzewa składniowe ([InscriptionalNode](08_ast_nodes.md)) o kategorii zdaniowej `s` ([AjdukiewiczCategory](02_categories.md)).

---

## Graf Przepływu Danych (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    AST["InscriptionalNode (kategoria 's')"] --> APP["ProofNotebook.append_thesis()"]
    RULE["Nazwa reguły + indeksy przesłanek"] --> APP
    APP --> CHECK{"str(ast.category()) == 's'?"}
    CHECK -- "Tak" --> ENTRY["ThesisEntry (index, ast, rule, premises)"]
    CHECK -- "Nie" --> ERR["CategoryMismatchError"]
    ENTRY --> LIST["Wewnętrzny rejestr _theses"]
```

---

## Opis Klas i Metod

* **`ThesisEntry`**: Niemutowalny rekord (`frozen=True`) przechowujący kolejny numer tezy (`index`), drzewo AST (`ast`), nazwę użytej dyrektywy lub aksjomatu (`rule`) oraz krotkę indeksów przesłanek (`premises`).
* **`ProofNotebook`**:
  * `append_thesis(ast, rule, premises) -> ThesisEntry`: weryfikuje kategorię zdaniową `s` i dopisuje nowy wpis na koniec Zeszytu.
  * `get(index: int) -> ThesisEntry`: pobiera wpis tezy lub rzuca `DirectiveViolationError` przy błędnym indeksie.
  * `count() -> int` oraz `all_entries() -> List[ThesisEntry]`: metody inspekcyjne dla silnika dyrektyw i orkiestratora.

<!-- End of 11_notebook.pl.md -->
