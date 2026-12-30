---
position: 0300
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 10_test_phase2.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase2_parser.py` — Testy Składni RPN i Higieny Zmiennych (Faza 2)

Moduł realizuje dyrektywy **`[Test-First-Protocol:]`** oraz **`[Modular-Only:]`**, weryfikując działanie parsera [RpnParser](09_parser.md) oraz operacji drzewa [InscriptionalNode](08_ast_nodes.md) przed przejściem do implementacji pięciu dyrektyw Leśniewskiego.

---

## Graf Pokrycia Testowego (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase2Parser (unittest.TestCase)"] --> T1["test_combinator_identity_and_swap<br/>(DUP, SWAP -> krotka RPN)"]
    TEST --> T2["test_quantifier_and_alpha_conversion<br/>(@p Π, free_vars, p_alpha)"]
    TEST --> T3["test_rejects_category_and_stack_errors<br/>(CategoryMismatchError, StackUnderflowError)"]
```

---

## Uruchomienie Testów Fazy 1 i 2
Z poziomu katalogu głównego repozytorium:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 10_test_phase2.pl.md -->
