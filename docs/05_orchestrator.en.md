---
position: 0250
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 05_orchestrator_en.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `core/orchestrator.py` — Proof Session Orchestrator

This module implements the **`LmtrivOrchestrator`** class, coordinating execution across the closed symbol dictionary (`SymbolDictionary`), syntactic parser (`RpnParser`), and proof kernel (`ProofKernel`). In compliance with **`[HAL-Priority:]`**, the orchestrator performs zero filesystem I/O.

---

## Control Flow Graph (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CLI["cli/lmtriv_rpn.py<br/>(CLI Entry Point)"] --> LOADER["YamlConfigLoader"]
    LOADER --> DICT["SymbolDictionary"]
    DICT --> ORCH["LmtrivOrchestrator"]
    ORCH -- "_verify_minimum_alphabet()" --> CHECK{"V, U, F, E, B_V, S_int?"}
    CHECK -- "Present" --> SNAP["SessionSnapshot / Trace"]
    CHECK -- "Missing" --> ERR["LmtrivError"]
```

---

## Class & Method Reference

* **`SessionSnapshot`**: Immutable record (`frozen=True`) summarizing the active session: `session_id`, `total_symbols`, `role_breakdown`, `executed_steps`, and `last_status`.
* **`LmtrivOrchestrator`**:
  * `__init__(dictionary: SymbolDictionary, session_id: str = "SESSION-001")`: Initializes the session and immediately validates the minimum base alphabet (`V`, `U`, `F`, `E`, `B_V`, `S_int`).
  * `record_step(message: str) -> None`: Appends a deterministic audit entry to the session trace log.
  * `get_trace() -> List[str]`: Returns a copy of the session execution trace.
  * `snapshot() -> SessionSnapshot`: Produces a summary of registered symbols grouped by `SymbolRole`.
  * `inspect_symbol(token: str) -> str`: Returns a formatted description of a symbol or raises `UnknownSymbolError`.

<!-- End of 05_orchestrator_en.md -->


