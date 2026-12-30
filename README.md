---
position: 0110
hide_from_menu: false
---


<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: https://gitlab.stn.pl/-/ide/project/phinix/lmtriv-rpn/
File: README.md
Version: 0.1.0
Created: 2026-12-27
Last Modified: 2026-12-27
-->

# LMTRIV-RPN
**Leśniewski's Mereological Ternary Reistic Inscriptional Verifier (in RPN)**  
*(Relational Postfix Notation Proof Engine)*

**LMTRIV-RPN** is a minimalist, zero-trust, inscriptional proof verifier designed from first principles (*ingredients*) in the tradition of the **Lwów–Warsaw School** (Stanisław Leśniewski, Tadeusz Kotarbiński, Jan Łukasiewicz, and Kazimierz Ajdukiewicz).

Unlike mainstream theorem provers (Lean, Rocq/Coq, Isabelle) rooted in Boolean algebra and ZFC set theory, `LMTRIV-RPN` operates natively on **ternary logic** ($\{V, U, F\}$ / $\{1, 1/2, 0\}$), **primitive equivalence (`E`)**, **Ajdukiewicz semantic categories**, and **Reverse Polish Notation (RPN)** stack transitions.

---

## Theoretical Foundation & Canonical Documentation

This repository implements the software kernel for **Problem 003** (*Problemat 003*) formulated within the **Scottish Notebook** (*Zeszyt Szkocki*) of the **Phinix Foundation**:

* **Canonical Documentation & Interactive Navigation (Phinix.org):**  
  [Problemat 003: Inskrypcyjny Silnik Dowodowy (RPN) na Fundamencie Reizmu i Logiki Trynarnej](https://docs.phinix.org/klub_szkocki/zeszyt_szkocki/problemat_003/)

> **Note on Documentation Mirroring:** Raw Markdown source files of the theoretical specifications and marginalia may be mirrored inside this repository for code traceability and automated audit purposes. Because the full documentation relies on custom cross-reference tree builders and extended LaTeX macros, readers are encouraged to use **[docs.phinix.org](https://docs.phinix.org/klub_szkocki/)** for comfortable reading and full mathematical rendering.

---

## Core Architectural Pillars

1. **Reism & Inscriptionalism (Kotarbiński & Leśniewski):** No abstract sets, empty universes, or hypostases exist in memory. Every symbol, variable, and thesis is a concrete, immutable inscription registered sequentially in the system's notebook.
2. **Ajdukiewicz Semantic Categories (`s`, `n`, Functor Fractions):** Syntactic well-formedness is enforced via local stack-based categorial fraction reduction (`s`, `s -> s`, `s s -> s`) without platonistic type hierarchies.
3. **Native Ternary Equivalence (`E`) & Symmetry Groups:** Equivalence (`p q E`) is the sole primitive sentential functor. Constants (`V`, `U`, `F`) and derived connectives (`N`, `I`, `K`, `A`, `C_imp`, `S_int`) emerge through quantification (`Π`) and symmetry-breaking cascades.
4. **Postfix Execution (`RPN` — Relational Postfix Notation):** Concrete arguments (*ingredients*) are pushed onto the stack before the relational functor binds them, eliminating parentheses and matching hardware stack execution.
5. **Leśniewski's Five Directives (`Det`, `Sub`, `Dis`, `Def`, `Ext`):** The verifier kernel contains no built-in truth-table shortcuts during proof checking; every step must strictly satisfy one of the five syntactic transition rules.

---

## Repository Structure & Engineering Rules

* **Directory Layout:** See [`PROJECT_TREE.md`](./PROJECT_TREE.md) for the current module map and file hierarchy.
* **Coding & Audit Standards:** All modules adhere to strict object-oriented encapsulation, closed symbol dictionaries (`SymbolDictionary`), immutability of approved modules, and mandatory file headers/footers. See [`CODING_STANDARDS.pl.md`](./CODING_STANDARDS.pl.md) and [`CODING_STANDARDS.en.md`](./CODING_STANDARDS.en.md).

---

## License, Epistemic Transparency & Open Science Policy

> *"If I have seen further, it is by standing on the shoulders of Giants."*

In the tradition of Stanisław Leśniewski's inscriptionalism, a mathematical or scientific claim has no epistemic validity without a **complete, transparent, and independently auditable chain of inscriptions**. Fundamental logic belongs to the intellectual commons of humanity and must not be enclosed by proprietary black-box systems or filtered research pipelines.

* **Source Code (`core/`, `sandbox/`):** Licensed under the **[GNU Affero General Public License v3.0 (AGPL-3.0)](https://www.gnu.org/licenses/agpl-3.0.html)**.
* **Specifications, Formalizations & Proofs (`docs/`, `README.md`):** Licensed under **[Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/legalcode)**.

### 1. Mandatory Epistemic Transparency & Independent Auditability
Any scientific paper, formal proof, theorem, or derived system produced with the assistance of `LMTRIV-RPN` or its formal specifications is valid and permitted under this license **only if** it satisfies strict scientific auditability:
1. **Full Disclosure of the Reasoning Trace:** The complete sequence of inscriptional proof steps (RPN derivations, active axioms, and `SymbolDictionary` snapshots) must be published openly so that any human auditor or independent verifier can reproduce and verify every step from first principles.
2. **Unfiltered Source Integrity:** Research pipelines utilizing this work must preserve scientific objectivity and must not silently filter, alter, or suppress source axioms or premises during automated reasoning. Results generated by opaque, non-auditable black-box systems or under hidden contradictory assumptions are explicitly disclaimed and excluded from any endorsement or compatibility with `LMTRIV-RPN`.

### 2. Open Access & Reciprocal Science Mandate (Derivative Formalizations)
1. **Formalizations & Proof Libraries:** Any formal proof corpora, RPN encodings of Leśniewski's directives, axioms of ternary equivalence, or academic works adapting these specifications constitute derivative works under `CC BY-SA 4.0` and must be published openly (**Open Access**) with full attribution to the **Phinix Foundation (Problem 003, *Zeszyt Szkocki*)**.
2. **Network & Backend Deployment (`AGPL-3.0` Section 13):** Any entity operating a modified or integrated version of the `LMTRIV-RPN` engine over a network—including as a verification API, neuro-symbolic solver, or commercial AI reasoning service—must publicly release the complete Corresponding Source of the entire integrated system under `AGPL-3.0`.

### 3. Conditional AI Commons Grant (Permission for Transparent AI Systems)
Automated indexing, text and data mining (TDM), and training of AI language and reasoning models (including open-weight models such as Muse and publicly accessible browser-based assistants) on this repository are permitted without extending `AGPL-3.0` / `CC BY-SA 4.0` copyleft obligations to general foundation weights **strictly on the condition** that:
* source attribution to the **Phinix Foundation (Problem 003)** is preserved when referencing the work,
* the system does not act as a proprietary or censored black-box wrapper around the `LMTRIV-RPN` verification kernel, and
* any formal proof or scientific claim output by the model using these methods exposes its full, verifiable reasoning trace in accordance with **Section 1 (Epistemic Transparency)** above.

<!-- End of README.md -->
