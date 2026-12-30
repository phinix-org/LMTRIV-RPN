---
position: 0250
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 05_orchestrator_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/orchestrator.py` — Orkiestrator Sesji Dowodowej

Moduł implementuje klasę **`LmtrivOrchestrator`**, która spina przepływ pomiędzy zamkniętym słownikiem (`SymbolDictionary`), warstwą składniową (`RpnParser`) oraz jądrem dyrektyw (`ProofKernel`). Zgodnie z **`[HAL-Priority:]`** orkiestrator nie wykonuje żadnych operacji dyskowych I/O.

---

## Graf Przepływu Sterowania (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CLI["cli/lmtriv_rpn.py<br/>(Punkt wejścia CLI)"] --> LOADER["YamlConfigLoader"]
    LOADER --> DICT["SymbolDictionary"]
    DICT --> ORCH["LmtrivOrchestrator"]
    ORCH -- "_verify_minimum_alphabet()" --> CHECK{"V, U, F, E, B_V, S_int?"}
    CHECK -- "Tak" --> SNAP["SessionSnapshot / Trace"]
    CHECK -- "Brak" --> ERR["LmtrivError"]
```

---

## Opis Klas i Metod

* **`SessionSnapshot`**: Niemutowalny rekord (`frozen=True`) raportujący stan bieżącej sesji: `session_id`, `total_symbols`, `role_breakdown`, `executed_steps` oraz `last_status`.
* **`LmtrivOrchestrator`**:
  * `__init__(dictionary: SymbolDictionary, session_id: str = "SESSION-001")`: Inicjalizuje sesję i natychmiast uruchamia walidację minimalnego alfabetu (`V`, `U`, `F`, `E`, `B_V`, `S_int`).
  * `record_step(message: str) -> None`: Rejestruje kolejny deterministyczny krok w dzienniku sesji.
  * `get_trace() -> List[str]`: Zwraca kopię śladu wykonania.
  * `snapshot() -> SessionSnapshot`: Generuje podsumowanie stanu słownika z podziałem na role (`SymbolRole`).
  * `inspect_symbol(token: str) -> str`: Zwraca sformatowany opis symbolu lub rzuca `UnknownSymbolError`.

<!-- End of 05_orchestrator_pl.md -->


