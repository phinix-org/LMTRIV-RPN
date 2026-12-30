---
position: 0340
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 14_gates_2x2.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/gates_2x2.py` — 16 Bramek Kropkowych Leśniewskiego (`[2 × 2]`)

Moduł implementuje warstwę abstrakcji sprzętowej (`[HAL-Priority:]`) odwzorowującą 16 dwuwejściowych bramek logicznych Stanisława Leśniewskiego w zapisie kropkowym `[2 × 2]` (`([A, B] / [A, B])`, posiadających bezpośrednią realizację fotoniczną w *Light: Science & Applications*, `doi.org/10.1038/s41377-026-02255-z`).

---

## Graf Architektury Bramki i Sygnałów (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    SIG["Sygnały wejściowe A, B<br/>(wyłącznie {V, U, F})"] --> VAL["LesniewskiGateBank2x2.validate_signal()"]
    VAL -- "Spoza {V, U, F}" --> ERR["SemanticLeakageError"]
    VAL -- "Poprawne" --> GATE["DotGate2x2 (1 z 16)<br/>Konfiguracja sterująca [2 × 2]"]
    GATE --> EVAL["Ewaluator trynarny (oracle_l3.py)"]
```

---

## Opis Klas i Metod

* **`DotGate2x2`**: Niemutowalny rekord (`frozen=True`) opisujący pojedynczą bramkę kropkową Leśniewskiego:
  * `symbol: str` — kanoniczny identyfikator z alfabetu (`V_2`, `F_2`, `E`, `J`, `K`, `D`, `A`, `X`, `C_imp`, `L`, `B`, `R`, `I`, `G`, `H`, `M`),
  * `name: str` — nazwa funkcjonalna bramki,
  * `dots: Tuple[bool, bool, bool, bool]` — 4-punktowa sygnatura sterowania `[2 × 2]` dla par biegunowych `(VV, VF, FV, FF)`.
* **`LesniewskiGateBank2x2`**:
  * `get_gate(symbol: str) -> DotGate2x2`: pobiera konfigurację bramki lub rzuca `UnknownSymbolError`.
  * `validate_signal(signal: str) -> str`: egzekwuje dyrektywę **`[No-Hardcode:]`** — przepuszcza wyłącznie tokeny `'V'`, `'U'`, `'F'`, odrzucając wszelkie liczby (`0.5`, `1`, `0`) wyjątkiem `SemanticLeakageError`.

<!-- End of 14_gates_2x2.pl.md -->
