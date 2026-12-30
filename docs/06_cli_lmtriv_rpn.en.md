---
position: 0260
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 06_cli_lmtriv_rpn_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `cli/lmtriv_rpn.py` — Terminal Entry Point (`lmtriv-rpn` / `lmtriv`)

This module implements the **`[Entry-Point-Isolation:]`** directive. It is the sole file in the entire repository containing an `if __name__ == "__main__":` block, exposing the **`LmtrivCliRunner`** class invoked via `lmtriv-rpn` or its alias `lmtriv`.

---

## Execution Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CMD["Terminal: lmtriv / lmtriv-rpn"] --> EP["LmtrivCliRunner.entrypoint()"]
    EP --> RUN["LmtrivCliRunner.run()"]
    RUN --> YAML["YamlConfigLoader.load_into()"]
    YAML --> ORCH["LmtrivOrchestrator"]
    ORCH -- "Success (exit 0)" --> OUT["SessionSnapshot / inspect_symbol"]
    ORCH -- "LmtrivError (exit 1)" --> ERR["stderr: [LMTRIV-ERROR]"]
```

---

## Class & Method Reference (`LmtrivCliRunner`)

* **`__init__(argv: Optional[List[str]] = None)`**: Accepts an explicit argument vector, enabling direct unit testing without spawning OS subprocesses.
* **`run() -> int`**: Loads the YAML alphabet (`-c/--config`), initializes `LmtrivOrchestrator` (`-s/--session`), executes symbol inspection (`-i/--inspect`) or prints the session snapshot, and catches `LmtrivError` cleanly with exit codes `0` or `1`.
* **`entrypoint() -> None`**: Class method registered in `pyproject.toml` as both `lmtriv-rpn` and `lmtriv`.

<!-- End of 06_cli_lmtriv_rpn_en.md -->



