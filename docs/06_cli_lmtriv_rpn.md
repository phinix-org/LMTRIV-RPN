---
position: 0260
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 06_cli_lmtriv_rpn_pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `cli/lmtriv_rpn.py` — Punkt Wejścia Terminala (`lmtriv-rpn` / `lmtriv`)

Moduł realizuje dyrektywę **`[Entry-Point-Isolation:]`**. Jest jedynym plikiem w całym repozytorium posiadającym blok `if __name__ == "__main__":` i udostępnia klasę **`LmtrivCliRunner`** uruchamianą z terminala pod nazwą `lmtriv-rpn` lub skrótem `lmtriv`.

---

## Graf Przepływu Uruchomienia (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CMD["Terminal: lmtriv / lmtriv-rpn"] --> EP["LmtrivCliRunner.entrypoint()"]
    EP --> RUN["LmtrivCliRunner.run()"]
    RUN --> YAML["YamlConfigLoader.load_into()"]
    YAML --> ORCH["LmtrivOrchestrator"]
    ORCH -- "Sukces (kod 0)" --> OUT["SessionSnapshot / inspect_symbol"]
    ORCH -- "LmtrivError (kod 1)" --> ERR["stderr: [LMTRIV-ERROR]"]
```

---

## Opis Klasy i Metod (`LmtrivCliRunner`)

* **`__init__(argv: Optional[List[str]] = None)`**: Przyjmuje listę argumentów CLI (ułatwia bezinwazyjne testowanie jednostkowe bez wywoływania podprocesów).
* **`run() -> int`**: Ładuje konfigurację YAML (`-c/--config`), inicjalizuje `LmtrivOrchestrator` (`-s/--session`), obsługuje inspekcję symbolu (`-i/--inspect`) lub wypisuje migawkę sesji. Przechwytuje wszystkie wyjątki `LmtrivError` i zwraca kod wyjścia `0` lub `1`.
* **`entrypoint() -> None`**: Metoda klasowa rejestrowana w `pyproject.toml` jako komenda systemowa `lmtriv-rpn` oraz alias `lmtriv`.

<!-- End of 06_cli_lmtriv_rpn_pl.md -->



