---
position: 0270
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 07_test_phase1_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase1_envelope.py` — Testy Otoczki Technicznej (Faza 1)

Moduł realizuje dyrektywy **`[Test-First-Protocol:]`** oraz **`[Modular-Only:]`**, weryfikując całą ścieżkę otoczki technicznej przed przystąpieniem do budowy parsera RPN i jądra dyrektyw.

---

## Graf Pokrycia Testowego (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase1Envelope (unittest.TestCase)"] --> T1["test_ajdukiewicz_categories...<br/>(s/(s,s), s/(n,n), CategoryMismatchError)"]
    TEST --> T2["test_dictionary_rejects...<br/>(SymbolAlreadyExistsError, UnknownSymbolError)"]
    TEST --> T3["test_yaml_loader_populates...<br/>(27 tokenów z base_alphabet.yaml)"]
    TEST --> T4["test_orchestrator_validates...<br/>(wymóg V, U, F, E, B_V, S_int)"]
    TEST --> T5["test_cli_runner_snapshot...<br/>(kody wyjścia 0 i 1 dla lmtriv)"]
```

---

## Uruchomienie Testów
Z poziomu katalogu głównego repozytorium:
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 07_test_phase1_pl.md -->




