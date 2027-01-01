---
position: 0018
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: API_INDEX.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# API_INDEX.md — Kanoniczny Słownik Klas, Metod i Nazw Zmiennych

Centralny rejestr sygnatur publicznych oraz konwencji nazewnictwa zmiennych w repozytorium `lmtriv-rpn` (`v0.2.0`).

---

## 1. Moduły Jądra (`core/`)

* **`core/exceptions.py`**:
  * Klasy wyjątków: `LmtrivError` (bazowy), `UnknownSymbolError`, `SymbolAlreadyExistsError`, `CategoryMismatchError`, `StackUnderflowError`, `ScopeHygieneError`, `DirectiveViolationError`, `SemanticLeakageError`.
  * Atrybuty: `message: str`, `token: Optional[str]`.
* **`core/categories.py`**:
  * `AjdukiewiczCategory(result: Optional[str], args: Tuple[AjdukiewiczCategory, ...])`
  * Metody: `.from_notation(notation: str)`, `.sentence()`, `.name()`, `.functor(result, args)`, `.is_primitive()`, `.apply(arg_categories)`.
* **`core/dictionary.py`**:
  * `SymbolRole(Enum)`: `CONSTANT`, `VARIABLE`, `PRIMITIVE_FUNCTOR`, `DEFINED_FUNCTOR`, `COMBINATOR`, `QUANTIFIER`.
  * `SymbolEntry(token, role, category, description, definition)`.
  * `SymbolDictionary`: `.register(...)`, `.get(token)`, `.contains(token)`, `.entries_by_role(role)`, `.role_counts()`, `.total_count()`.
* **`core/orchestrator.py`**:
  * `LmtrivOrchestrator(dictionary: SymbolDictionary)`
  * Metody i pola: `.dictionary`, `.validate_minimum_alphabet()`, `.describe_symbol(token)`, `.render_status_snapshot()` (lub `.format_status_report()`), `.audit_trail`.
* **`core/ast_nodes.py`**:
  * `InscriptionalNode` (ABC): `.category()`, `.to_rpn()`, `.free_vars()`, `.substitute(var_name, replacement)`.
  * `AtomNode(token, atom_category, is_variable)`, `AppNode(functor_token, functor_category, args)`, `ForallNode(bound_var, body)`.
* **`core/stack_ops.py` & `core/quantifier_ops.py` & `core/parser.py`**:
  * `RpnStackCombinators.apply_combinator(token, stack)` (`DUP`, `SWAP`, `OVER`, `ROT`, `DROP`).
  * `RpnQuantifierBinder.bind_universal(binder_token, stack, dictionary)` (`@var Π`).
  * `RpnParser(dictionary).parse(tokens: Sequence[str]) -> InscriptionalNode`.
* **`core/notebook.py`**:
  * `ThesisEntry(index: int, ast: InscriptionalNode, rule: str, premises: Tuple[int, ...])`.
  * `ProofNotebook`: `.append_thesis(ast, rule, premises)`, `.get(index)`, `.count()`, `.all_entries()`.
* **`core/directives_core.py`, `core/directive_def.py`, `core/directive_ext.py`**:
  * `LesniewskiCoreDirectives(dictionary, notebook)`: `.assert_axiom(tokens)`, `.rule_det(idx_premise, idx_equiv)`, `.rule_sub(idx_thesis, var_name, replacement_tokens)`, `.rule_dis(idx_equiv)`.
  * `LesniewskiDefDirective(dictionary, notebook)`: `.apply_def(new_symbol, body_tokens, cat_notation)`.
  * `LesniewskiExtDirective(dictionary, notebook)`: `.apply_ext(functor_left, functor_right)`.
* **`core/gates_2x2.py` & `core/oracle_l3.py`**:
  * `DotGate2x2(symbol, name, dots)` oraz `LesniewskiGateBank2x2`: `.GATES` (16 bramek), `.get_gate(symbol)`, `.validate_signal(signal)`.
  * `TernaryOracleL3`: `.eval_unary(op, a)`, `.eval_binary(op, a, b)`.

---

## 2. Warstwa Zewnętrzna (`sandbox/` i `cli/`)

* **`sandbox/yaml_loader.py`**: `YamlConfigLoader(yaml_path).load_into(dictionary: SymbolDictionary) -> int`.
* **`sandbox/axiom_loader.py`**: `YamlAxiomLoader(yaml_path).load_into(dictionary: SymbolDictionary, notebook: ProofNotebook) -> int`.
* **`sandbox/benchmark_runner.py`**: `LmtrivBenchmarkRunner(dictionary: SymbolDictionary).run_all() -> List[str]`.
* **`cli/lmtriv_rpn.py`**: `LmtrivCliRunner(argv).run() -> int`, `LmtrivCliRunner.entrypoint() -> None` (flagi `-c`, `-i`, `-b`, `-p`).

---

## 3. Kanoniczny Słownik Nazw Zmiennych i Parametrów

| Nazwa zmiennej / parametru | Typ | Przeznaczenie i domena |
| :--- | :--- | :--- |
| `dictionary` | `SymbolDictionary` | Zamknięty rejestr dozwolonych symboli sesji |
| `notebook` | `ProofNotebook` | Niemutowalny rejestr zweryfikowanych tez kategorii `s` |
| `tokens` / `body_tokens` | `List[str]` / `Sequence[str]` | Strumień wejściowy atomów i funktorów RPN |
| `stack` | `List[InscriptionalNode]` | Stos roboczy parsera RPN |
| `cat` / `arg_cat` | `AjdukiewiczCategory` | Kategoria składniowa (`s`, `n`, `s/(s,s)`) |
| `ast` / `node` / `body` | `InscriptionalNode` | Węzeł inskrypcyjnego drzewa składniowego |
| `bound_var` / `var_name` | `str` | Nazwa zmiennej wiązanej kwantyfikatorem lub podstawianej |
| `idx_premise` / `idx_equiv` | `int` | Indeks przesłanki lub równoważności `E` w `ProofNotebook` |
| `sig_a` / `sig_b` | `str` | Czysty sygnał trynarny ze zbioru `{"V", "U", "F"}` |

<!-- End of API_INDEX.md -->
