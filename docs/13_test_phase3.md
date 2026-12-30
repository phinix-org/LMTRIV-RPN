---
position: 0330
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 13_test_phase3.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `tests/test_phase3_directives.py` — Testy Pięciu Dyrektyw Leśniewskiego (Faza 3)

Moduł realizuje dyrektywy **`[Test-First-Protocol:]`** oraz **`[Modular-Only:]`**, weryfikując działanie wszystkich pięciu reguł wnioskowania ([LesniewskiCoreDirectives](12_directives.md), `LesniewskiDefDirective`, `LesniewskiExtDirective`) na Zeszycie Tez ([ProofNotebook](11_notebook.md)).

---

## Graf Pokrycia Testowego (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart LR
    TEST["TestPhase3Directives (unittest.TestCase)"] --> T1["test_sub_and_det_derivation<br/>(Sub + Det -> dowód V)"]
    TEST --> T2["test_dis_def_and_ext_directives<br/>(Dis, Def N, Ext N B_V)"]
```

---

## Uruchomienie Testów Faz 1–3
Z poziomu katalogu głównego repozytorium:
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

<!-- End of 13_test_phase3.pl.md -->
