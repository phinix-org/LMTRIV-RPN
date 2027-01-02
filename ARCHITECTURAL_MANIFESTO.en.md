---
position: 0115
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: ARCHITECTURAL_MANIFESTO.en.md
Version: 0.1.0
Created: 2027-01-01
Last Modified: 2027-01-01
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# Architectural & Philosophical-Physical Manifesto (`LMTRIV-RPN`)

This document serves as the **canonical specification of design assumptions** for the **`LMTRIV-RPN`** verifier. Its purpose is to establish a clear boundary between:

1. **Intentional computational and physical innovations** relative to the historical works of Stanisław Leśniewski, Tadeusz Kotarbiński, and Jan Łukasiewicz, and
2. **Implementation shortcuts ("ZFC / Boolean algebra leaks")**, which must be systematically eliminated during formal audits.

This document is the **authoritative reference baseline for all independent auditors (human and AI)** reviewing the `LMTRIV-RPN` repository.

---

## Conceptual Architecture Graph: Philosophical Foundations to Execution

```mermaid
flowchart TD
    PHIL["Lwów–Warsaw School<br/>(Leśniewski, Kotarbiński, Łukasiewicz, Ajdukiewicz)"] --> PROC["Processual Reism<br/>(Matter = resonances & wavelets; relation is a concrete)"]
    PROC --> PHYS["Hardware Realization<br/>(16 [2 × 2] dot gates, AlGaN/GaN metasurfaces)"]
    PROC --> WAVE["Mereological Haar & Gabor Wavelets<br/>(Pure {V, U, F} ternarity without ℝ arithmetic)"]
    PROC --> RPN["Reverse Polish Notation (RPN)<br/>(Inscription stream + multi-layer SWAP stack)"]
    PHYS --> KERNEL["LMTRIV-RPN Verifier<br/>(Open deductive system + ProofNotebook)"]
    WAVE --> KERNEL
    RPN --> KERNEL
```

---

## 1. From Somatic Reism to Processual Reism

### 1.1. Refining Kotarbiński's Ontology in Light of Resonant Physics
Tadeusz Kotarbiński's classical **somatic reism** asserted that only static physical bodies exist, treating relations, properties, and events as mere figures of speech (*onomatoids*). Under the physical interpretation adopted in **`LMTRIV-RPN`**, this ontology is refined into **processual reism**:

* At the fundamental physical level, matter is an organization of **resonances and wavelets**.
* An interaction (relation) is not a disembodied Platonic abstraction—**interaction is a physical concrete** inseparable from reistic "matter."
* Within machine memory, we strictly reject Platonic hypostases (empty sets, infinite ZFC universes, `Type 0 : Type 1` hierarchies). The only entities existing in the verifier are **concrete physical inscriptions** recorded in the Proof Notebook (`ProofNotebook`) and **concrete resonant states** propagating through logic gates.

### 1.2. Separation of Gate Topology vs. Signal State
At first approximation, **ternarity does not reside in the static definition of a Leśniewski functor (gate), but in the physical state flowing through it**:

* **Leśniewski Functors (`[2 × 2]`):** All 16 two-input logic gates correspond to physical hardware topologies—notably programmable terahertz AlGaN/GaN HEMT metasurfaces (*Wang et al., Light: Science & Applications, 2026*, `doi.org/10.1038/s41377-026-02255-z`), where modulating two-dimensional electron gas (2DEG) density reconfigures gate behavior.
* **Signal States (`V`, `U`, `F`):** Resonant states propagating through a physical gate:
  * **`V` (*Verum* — Realization / Transmission):** constructive resonance, active signal propagation.
  * **`F` (*Falsum* — Extinction / Damping):** collective destructive damping (analogous to void regions in a Sierpiński gasket). `V` and `F` are naturally conjugate polar states.
  * **`U` (*Undetermined / Passive* — Energetically Passive State):** not merely epistemic ignorance, but a real physical state of uncoupled passive equilibrium (the transitional threshold between resonance and damping).

---

## 2. Why `{V, U, F}` Instead of `(1, 1/2, 0)` or `(1, 0, -1)`?
Representing ternary states numerically as `(1, 1/2, 0)` or `(1, 0, -1)` is a classic **"ZFC shortcut"** that smuggles the algebraic structure of the real number field $\mathbb{R}$ into logic:

1. It implies **linear comparability (total ordering)** of states ($0 < 1/2 < 1$ or $-1 < 0 < 1$).
2. It implies **addition and multiplication** of truth values (e.g., $\frac{1}{2} + \frac{1}{2} = 1$).

In **`LMTRIV-RPN`**, we operate exclusively on pure symbolic tokens **`{V, U, F}`**:

* State `U` does **not lie "halfway"** between `V` and `F` arithmetically—it is an orthogonal (energetically passive) state.
* Any floating-point arithmetic (`0.5`) entering the kernel is treated as a critical defect (`SemanticLeakageError`).

---

## 3. Mereological Haar and Gabor Wavelets
We treat Bolesław Sobociński's many-valued logic as a **composite system decomposable into elementary wavelet pulses**. To avoid smuggling Lebesgue integration over $L^2(\mathbb{R})$ (and thus ZFC set theory) into the foundation, we define **Mereological Haar and Gabor Wavelets** as purely discrete, reistic transitions between concretes:

* **Mereological Haar Wavelet:** an elementary, discrete polar jump between conjugate states `V` $\leftrightarrow$ `F`.
* **Mereological Gabor Wavelet:** a ternary realization of the Haar wavelet in which state **`U`** (energetically passive) acts as a physical localization window in time and frequency, enabling composite pulse synthesis without invoking continuous Gaussian functions.

---

## 4. RPN, the Role of `SWAP`, and the Quantifier $\Pi$ Scope Problem

### 4.1. Why RPN Over Historical Leśniewski Orthography?

1. Leśniewski's original bracket-and-dot notation is notoriously difficult to parse and historically hindered the adoption of Protothetic in computer science.
2. **Reverse Polish Notation (RPN)** is native to stack machines, eliminates parentheses, and mirrors physical causality: concrete input signals (`p`, `q`) arrive at the gate inputs first, and the functor (`E`) binds them at the end.

### 4.2. Multi-Layer Role of the `SWAP` Combinator
The role of `SWAP` in our calculus is **not simple argument commutation** (which is expressed via converse operators such as `B` for `C_imp`). Instead, **`SWAP` interleaves independent operator streams**:

* It parks an intermediate inscription onto a secondary stack layer (shift register) and retrieves it only after a sequence of operations on the top layer completes.
* In a quantifier-free (combinatory) calculus, this mechanism **eliminates the binding scope problem of the universal quantifier $\Pi$**, allowing complex derivations to execute as a flat, local inscription stream.
* *(Audit Note: In `v0.2.0`, `@var Π` remains available for quantifying over object names in Ontology and Mereology, whereas the target `v0.3.0+` architecture reduces the AST parser to a pure multi-layer stack automaton).*

---

## 5. Equivalence `E`, Open-System Incompleteness, and Słupecki's Theorem

1. **Ternarity as a Consequence of Equivalence `E`:** Although Leśniewski historically worked in two-valued logic, the structure of equivalence naturally generates a third value (*Neither-True-Nor-False*): negating a determinate state need not flip the system to the opposite pole, but opens the indeterminate equilibrium `U`.
2. **Open System & Incompleteness:** Leśniewski's logic is fundamentally an **open system**—new valid definitions (`Def`) and theorems can be appended to the Proof Notebook at any time. This openness entails Gödelian incompleteness: a proposition not yet derived or refuted at a given stage of notebook growth is not a "hidden Platonic truth," but holds an **objective state `U`** within the system.
3. **Interference Gate `S_int` (Słupecki Functor Equivalent):** By Jerzy Słupecki's theorem (1936), in ternary logic one cannot generate state `U` solely from pure polar inputs `V` and `F` using equivalence `E` alone without an additional operator. In **`LMTRIV-RPN`**, this role is fulfilled by the primitive physical wave-superposition functor **`S_int`** (`V F S_int = U`), which derives `U` as the physical interference outcome of opposite poles `V` and `F`.
4. **Extensionality (`Ext`) in Ternary Logic:** Equivalence `p q E` evaluates to `V` **if and only if** `p` and `q` share the exact same state (`V V E = V`, `U U E = V`, `F F E = V`). For `(V, U)`, the output is `U` (a non-thesis). Consequently, the extensionality directive `Ext` preserves full consistency provided it requires a **proven thesis evaluating to `V`** in the Proof Notebook as its premise.

---

## 6. Verified Lemma Directory vs. ZFC "Oracles"
In the target **`LMTRIV-RPN`** architecture:

* **No truth tables are hardcoded as external model-theoretic oracles.**
* Functor transition sets (`[2 × 2]` gate matrices) are treated as **compiled, previously proven theorems (lemmas)** stored in an open directory of validated files.
* Any "ZFC shortcuts" or Python `bool` (`True`/`False`) values uncovered during code audits in `core/` are classified as architectural defects scheduled for removal in [TODO.en.md](TODO.en.md).

<!-- End of ARCHITECTURAL_MANIFESTO.en.md -->
