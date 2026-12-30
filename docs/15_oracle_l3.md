---
position: 0350
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 15_oracle_l3.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/oracle_l3.py` — Audytor Semantyczny Trynarny (`V, U, F`)

Moduł implementuje niezależną wyrocznię semantyczną (`[HAL-Priority:]`, `[No-Hardcode:]`) służącą wyłącznie do weryfikacji regresyjnej oraz badania tabel prawdy na czystych symbolach `{V, U, F}` — bez żadnej arytmetyki i porządkowania liczb.

---

## Graf Wyprowadzenia Spójników (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    IN["Sygnały wejściowe A, B ∈ {V, U, F}"] --> VAL["LesniewskiGateBank2x2.validate_signal()"]
    VAL --> PRIM["Pierwotne tablice przejść:<br/>E, B_V, S_int"]
    PRIM --> NEG["Negacja symetryczna N:<br/>E(a, F)"]
    PRIM --> CONJ["Koniunkcja K:<br/>S_int(BothV, NoneF)"]
    NEG --> CONJ
    NEG --> ALT["Alternatywa A:<br/>N(K(N(a), N(b)))"]
    CONJ --> ALT
    CONJ --> IMP["Implikacja C_imp (Ł3):<br/>E(a, K(a, b))"]
    IMP --> REP["Implikacja odwrotna B:<br/>C_imp(b, a)"]
```

---

## Opis Klasy i Metod (`TernaryOracleL3`)

* **Tablice pierwotne (`E_TABLE`, `BV_TABLE`, `SINT_TABLE`):** Jawne mapowania krotek symboli `('V', 'U', 'F')` bez użycia wartości liczbowych.
* **`eval_unary(op: str, a: str) -> str`**: Ewaluuje operator jednoargumentowy (`B_V` lub negację `N`).
* **`eval_binary(op: str, a: str, b: str) -> str`**: Ewaluuje funktory pierwotne (`E`, `S_int`) oraz złożone (`K`, `A`, `C_imp`, `B`) bezpośrednio poprzez ich konstrukcje kombinatoryczne z bazy minimalnej `{E, B_V, S_int}`.

<!-- End of 15_oracle_l3.pl.md -->
