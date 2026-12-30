---
position: 0120
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: AI_CONTEXT.md
Version: 0.3.0
Created: 2026-12-29
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# AI_CONTEXT.md — Session Checkpoint & API Map

This checkpoint file (`[Session-Context-Checkpoint:]`) records the active repository state, relative file paths, and the public class/method contract map (`API Surface`) at the completion of **Phase 1 (Technical Envelope)**.

---

## 1. Repository Coordinates & Tracked Files

* **Base Raw URL:** `https://stn.pl`
* **Active Branch:** `main`
* **Current Step:** `[RPN-STEP-032]` — Phase 1 Complete (Ready for Commit & Phase 2 Start)

| Relative Path | Version | Status | Description |
| :--- | :--- | :--- | :--- |
| `README.md` / `README_pl.md` | `0.1.0` | `HUMAN-VERIFIED` | Main project documentation |
| `PROJECT_TREE.md` | `0.3.0` | `AGENT-GEN` | Canonical directory structure |
| `CODING_STANDARDS_pl.md` / `_en.md` | `0.3.0` | `HUMAN-VERIFIED` | Engineering & audit standards |
| `AI_CONTEXT.md` | `0.3.0` | `AGENT-GEN` | Session context & API surface map |
| `pyproject.toml` | `0.1.0` | `AGENT-GEN` | CLI entry points (`lmtriv-rpn`, `lmtriv`) |
| `config/base_alphabet.yaml` | `0.1.0` | `AGENT-GEN` | Declarative base alphabet (27 tokens) |
| `core/exceptions.py` | `0.1.0` | `AGENT-GEN` | Closed exception hierarchy (`LmtrivError`) |
| `core/categories.py` | `0.1.0` | `AGENT-GEN` | Ajdukiewicz categories (`AjdukiewiczCategory`) |
| `core/dictionary.py` | `0.1.0` | `AGENT-GEN` | Closed symbol registry (`SymbolDictionary`) |
| `core/orchestrator.py` | `0.1.0` | `AGENT-GEN` | Session coordinator (`LmtrivOrchestrator`) |
| `cli/lmtriv_rpn.py` | `0.1.0` | `AGENT-GEN` | Terminal runner (`LmtrivCliRunner`) |
| `sandbox/yaml_loader.py` | `0.1.0` | `AGENT-GEN` | Outer-layer YAML loader (`YamlConfigLoader`) |
| `tests/test_phase1_envelope.py` | `0.1.0` | `AGENT-GEN` | Phase 1 unit tests (`TestPhase1Envelope`) |

---

## 2. Public Class & Method Contract Map (`API Surface`)

* **`core/exceptions.py`**: `LmtrivError(message, token)`, `UnknownSymbolError`, `SymbolAlreadyExistsError`, `CategoryMismatchError`, `StackUnderflowError`, `DirectiveViolationError`, `SemanticLeakageError`.
* **`core/categories.py`**: `AjdukiewiczCategory(result, args, atom)` — `.sentence()`, `.name()`, `.functor(result, args)`, `.from_notation(notation)`, `.apply(given_args)`, `.is_atomic()`, `.arity()`.
* **`core/dictionary.py`**: `SymbolRole(Enum)`, `SymbolEntry(token, role, category, definition, description)`, `SymbolDictionary` — `.register(...)`, `.get(token)`, `.contains(token)`, `.list_by_role(role)`, `.total_count()`.
* **`core/orchestrator.py`**: `SessionSnapshot(...)`, `LmtrivOrchestrator(dictionary, session_id)` — `.record_step(message)`, `.get_trace()`, `.snapshot()`, `.inspect_symbol(token)`.
* **`sandbox/yaml_loader.py`**: `YamlConfigLoader(config_path)` — `.load_into(dictionary)`.
* **`cli/lmtriv_rpn.py`**: `LmtrivCliRunner(argv)` — `.run() -> int`, `.entrypoint() -> None`.

---

## 3. Recommended Commit Message (`[Commit-Discipline:]`)

```text
[RPN-STEP-032] Implement Phase 1 technical envelope, dictionary, orchestrator, and lmtriv CLI
```

---

## 4. Next Planned Atomic Steps (Phase 2: RPN Syntax & AST)

1. Implement `core/ast_nodes.py` + `docs/08_ast_nodes_pl.md` & `docs/08_ast_nodes_en.md`.
2. Implement `core/parser.py` + `docs/09_parser_pl.md` & `docs/09_parser_en.md`.
3. Implement `tests/test_phase2_parser.py` + bilingual docs.

<!-- End of AI_CONTEXT.md -->
