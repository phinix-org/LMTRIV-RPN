---
position: 0280
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 08_ast_nodes.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/ast_nodes.py` — Inskrypcyjne Drzewo Składniowe (AST)

Moduł definiuje niemutowalne węzły inskrypcyjnego drzewa składniowego powstającego po sparsowaniu strumienia RPN przez [RpnParser](09_parser.md). Zobacz także specyfikację kategorii [AjdukiewiczCategory](02_categories.md) oraz zamknięty rejestr [SymbolDictionary](03_dictionary.md).

---

## Graf Hierarchii i Higieny Zmiennych (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    BASE["InscriptionalNode (ABC)<br/>category(), to_rpn(), free_vars(), substitute()"] --> ATOM["AtomNode<br/>(Stała lub zmienna ze słownika)"]
    BASE --> APP["AppNode<br/>(Aplikacja funktora do argumentów)"]
    BASE --> FORALL["ForallNode<br/>(Kwantyfikacja: body @var Π)"]
    FORALL --> CHECK{"bound_var w replacement.free_vars()?"}
    CHECK -- "Tak (kolizja)" --> ALPHA["Alfa-konwersja: var -> var_alpha"]
    CHECK -- "Nie (bezpiecznie)" --> SUB["Rekurencyjne substitute() w body"]
```

---

## Opis Klas i Metod

* **`InscriptionalNode(ABC)`**: Abstrakcyjna klasa bazowa wymuszająca cztery operacje inskrypcyjne: `category()`, `to_rpn()`, `free_vars()` oraz `substitute(var_name, replacement)`.
* **`AtomNode`**: Niemutowalny liść reprezentujący pojedynczą stałą (`V`, `U`, `F`) lub zadeklarowaną zmienną (`is_variable=True`).
* **`AppNode`**: Węzeł aplikacji funktora (`functor_token`) do krotki podwyrażeń (`args`). Metoda `category()` weryfikuje zgodność typów przez `functor_category.apply()`.
* **`ForallNode`**: Węzeł kwantyfikatora ogólnego Leśniewskiego (`<body> @<bound_var> Π`). Metoda `substitute()` chroni przed przechwytywaniem zmiennych wolnych poprzez automatyczną \(\alpha\)-konwersję (`var_alpha`).

<!-- End of 08_ast_nodes.pl.md -->
