---
position: 0320
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 12_directives.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/directives_*.py` — Pięć Dyrektyw Dowodowych Leśniewskiego

Moduły realizują Warstwę III (czysto syntaktyczne reguły transformacji napisów) bez jakiegokolwiek dostępu do ewaluatora semantycznego (`[HAL-Priority:]`). Każda nowa teza trafia bezpośrednio do [ProofNotebook](11_notebook.md) po walidacji przez [RpnParser](09_parser.md) i [SymbolDictionary](03_dictionary.md).

---

## Graf Przepływu Dyrektyw (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    NOTEBOOK["ProofNotebook<br/>(Rejestr zweryfikowanych tez)"] --> CORE["LesniewskiCoreDirectives<br/>(core/directives_core.py)"]
    CORE -- "Det (Odrywanie)" --> NOTEBOOK
    CORE -- "Sub (Podstawianie)" --> NOTEBOOK
    CORE -- "Dis (Rozdzielanie)" --> NOTEBOOK
    DICT["SymbolDictionary"] --> DEF["LesniewskiDefDirective<br/>(core/directive_def.py)"]
    DEF -- "Def (Nowy funktor + teza)" --> NOTEBOOK
    DICT --> EXT["LesniewskiExtDirective<br/>(core/directive_ext.py)"]
    EXT -- "Ext (Równoważność funktorów)" --> NOTEBOOK
```

---

## Opis Klas i Metod

* **`LesniewskiCoreDirectives` (`core/directives_core.py`)**:
  * `assert_axiom(tokens)`: parsuje ciąg RPN i dopisuje aksjomat startowy do Zeszytu.
  * `rule_det(idx_premise, idx_equiv)`: **Dyrektywa Odrywania (*Det*)** — z tez `A` oraz `(A B E)` wyprowadza `B`.
  * `rule_sub(idx_thesis, var_name, replacement_tokens)`: **Dyrektywa Podstawiania (*Sub*)** — podstawia wyrażenie za zmienną wolną lub związaną kwantyfikatorem ogólnym `Π` z ochroną przed przechwytywaniem zmiennych ([InscriptionalNode](08_ast_nodes.md)).
  * `rule_dis(idx_equiv)`: **Dyrektywa Rozdzielania (*Dis*)** — rozdziela kwantyfikator ogólny nad równoważnością (`(A B E) @x Π` \(\to\) `(A @x Π) (B @x Π) E`).
* **`LesniewskiDefDirective` (`core/directive_def.py`)**:
  * `apply_def(new_symbol, body_tokens, cat_notation)`: **Dyrektywa Definicyjna (*Def*)** — rejestruje nowy funktor w słowniku i dopisuje równoważność definicyjną do Zeszytu.
* **`LesniewskiExtDirective` (`core/directive_ext.py`)**:
  * `apply_ext(functor_left, functor_right)`: **Dyrektywa Ekstensjonalności (*Ext*)** — podnosi równoważność `E` na poziom dwóch funktorów o identycznej kategorii Ajdukiewicza.

<!-- End of 12_directives.pl.md -->
