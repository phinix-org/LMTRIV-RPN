---
position: 0370
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: 17_benchmark_runner.pl.md
Version: 0.1.0
Created: 2026-12-30
Last Modified: 2026-12-30
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# `sandbox/benchmark_runner.py` — Automatyczne Benchmarki Dowodowe

Moduł zewnętrznej warstwy integracyjnej spajający jądro syntaktyczne ([LesniewskiCoreDirectives](12_directives.md), [ProofNotebook](11_notebook.md)) z warstwą sprzętowo-semantyczną ([LesniewskiGateBank2x2](14_gates_2x2.md), [TernaryOracleL3](15_oracle_l3.md)) w ramach jednego polecenia `lmtriv -b`.

---

## Graf Przepływu Benchmarków (`[Flow-And-Reasoning-Graphs:]`)

```mermaid
flowchart TD
    CLI["cli/lmtriv_rpn.py<br/>(Flaga -b / --benchmark)"] --> RUNNER["LmtrivBenchmarkRunner.run_all()"]
    RUNNER --> B1["Benchmark 1: Jądro Syntaktyczne<br/>(AXIOM, Sub, Det, Def -> Zeszyt Tez)"]
    RUNNER --> B2["Benchmark 2: Warstwa HAL i L3<br/>(16 bramek [2 × 2], S_int(V,F)=U, C_imp(U,U)=V)"]
    B1 --> REP["Raport tekstowy na stdout"]
    B2 --> REP
```

---

## Opis Klasy i Metod (`LmtrivBenchmarkRunner`)

* **`__init__(dictionary: SymbolDictionary)`**: Przyjmuje zainicjalizowany słownik symboli ([SymbolDictionary](03_dictionary.md)).
* **`run_all() -> List[str]`**: Wykonuje kolejno dwa deterministyczne scenariusze weryfikacyjne:
  1. **Benchmark 1 (Prototetyka):** wpisuje aksjomaty startowe, wykonuje podstawienie (`Sub`), odrywanie (`Det`) oraz rejestruje negację symetryczną `N` poprzez dyrektywę `Def`.
  2. **Benchmark 2 (16 Bramek `[2 × 2]` i Interferencja `S_int`):** potwierdza dostępność pełnego banku 16 bramek kropkowych oraz wyprowadzenie węzła interferencyjnego `U` z biegunów `V` i `F`.

<!-- End of 17_benchmark_runner.pl.md -->
