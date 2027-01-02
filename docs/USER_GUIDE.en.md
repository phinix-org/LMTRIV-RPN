---
position: 0400
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: USER_GUIDE.en.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# User Guide — `LMTRIV-RPN`

**`LMTRIV-RPN`** is an inscriptional proof verifier grounded in Stanisław Leśniewski's systems (Ternary Protothetic, Ontology, Mereology), Ajdukiewicz categorial grammar, and parenthesis-free Reverse Polish Notation (RPN).

---

## 1. Command-Line Usage (`CLI`)

After installing the package ([local installation HowTo](01_pyproject.md)), the `lmtriv` and `lmtriv-rpn` commands are available:

* `lmtriv` — loads the default alphabet (`config/base_alphabet.yaml`) and prints the session status snapshot.
* `lmtriv -i S_int` — displays the syntactic category, role, and description of a registered dictionary symbol.
* `lmtriv -b` — executes automated benchmarks: Protothetic proof derivation and 16 dot gates `[2 × 2]` audit.
* `lmtriv -p config/axioms_protothetic.yaml` — runs a YAML proof scenario and prints the verified Proof Notebook.
* `lmtriv -c path/alphabet.yaml -p path/proof.yaml` — executes a proof against a custom alphabet file.

---

## 2. Authoring YAML Proof Scenarios

A proof scenario file consists of three optional sections processed sequentially by [YamlAxiomLoader](18_axiom_loader.md):

```yaml
axioms:
  - id: "A1"
    tokens: "p p E @p Π"
    description: "Identity axiom"

definitions:
  - id: "D1"
    symbol: "N"
    category: "s/s"
    tokens: "F E"
    description: "Symmetric negation"

steps:
  - rule: "Sub"
    thesis: "0"
    var: "p"
    tokens: "V"
```

### Supported Rules in `steps:`
* **`Sub` (Substitution):** parameters `thesis` (thesis index), `var` (variable name), `tokens` (RPN expression).
* **`Det` (Detachment):** parameters `premise` (index of `A`), `equiv` (index of `A B E`).
* **`Dis` (Distribution):** parameter `equiv` (index of `(A B E) @x Π`).
* **`Ext` (Extensionality):** parameters `left` and `right` (two functor tokens sharing an identical category).

---

## 3. Negative Verification & Syntax Hygiene

The verifier enforces a strict **Fail-Fast** policy: any undeclared token, Ajdukiewicz category mismatch, or stack underflow immediately rejects the expression with `[LMTRIV-ERROR]` and exit code `1`, preventing invalid entries from entering [ProofNotebook](11_notebook.md).

<!-- End of USER_GUIDE.en.md -->

