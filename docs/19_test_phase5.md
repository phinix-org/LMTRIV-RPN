---
position: 0390
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 19_test_phase5.pl.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase5_axioms.py` — Testy Deklaratywnych Baz Aksjomatów (Faza 5)

Moduł realizuje dyrektywy **`[Test-First-Protocol:]`**, **`[Modular-Only:]`** oraz **`[Single-Source-of-Truth:]`**, weryfikując wczytywanie baz aksjomatów i definicji z plików YAML ([YamlAxiomLoader](18_axiom_loader.md)) do Zeszytu Tez ([ProofNotebook](11_notebook.md)) oraz automatyczne wyprowadzanie tez.

---

## Graf Pokrycia Testowego (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase5Axioms (unittest.TestCase)"] --> T1["test_loads_protothetic_axioms_and_derives_thesis<br/>(6 wpisów z axioms_protothetic.yaml + Sub/Det)"]
    TEST --> T2["test_loads_ontology_and_mereology_axioms<br/>(4 wpisy z axioms_ontology_mereo.yaml: ε, cz)"]
    TEST --> T3["test_missing_axiom_file_raises_error<br/>(LmtrivError dla brakującego pliku)"]
```

---

## Uruchomienie Pełnego Zestawu Testów (Fazy 1–5)
Z poziomu katalogu głównego repozytorium:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 19_test_phase5.pl.md -->
