---
position: 0210
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: TEST_examples.md
Version: 0.2.0
Created: 2026-12-31
Last Modified: 2027-01-02
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# TEST examples and results

### **lmtriv-rpn$** `python3 -m unittest discover -s tests -p "test_*.py" -v`

```text
test_ajdukiewicz_categories_parsing_and_reduction (test_phase1_envelope.TestPhase1Envelope.test_ajdukiewicz_categories_parsing_and_reduction)
Sprawdza parsowanie zapisu ułamkowego i poprawną redukcję kategorii. ... ok
test_cli_runner_snapshot_and_symbol_inspection (test_phase1_envelope.TestPhase1Envelope.test_cli_runner_snapshot_and_symbol_inspection)
Weryfikuje kody wyjścia LmtrivCliRunner dla poprawnych i błędnych flag. ... === LMTRIV-RPN [SESSION-001] ===
Zarejestrowane symbole: 27 | Rozkład ról: {'constant': 3, 'variable': 13, 'primitive_functor': 5, 'defined_functor': 0, 'combinator': 5, 'quantifier': 1}
Status: Zweryfikowano minimalny alfabet bazowy (V, U, F, E, B_V, S_int).
  [0001] Zweryfikowano minimalny alfabet bazowy (V, U, F, E, B_V, S_int).
S_int [primitive_functor] :: s/(s,s) — Superpozycja interferencyjna fal (wyprowadza U z V i F)
[LMTRIV-ERROR] Niezadeklarowany symbol spoza słownika: 'MISSING_TOKEN'. [token: 'MISSING_TOKEN']
ok
test_dictionary_rejects_unknown_and_duplicate_symbols (test_phase1_envelope.TestPhase1Envelope.test_dictionary_rejects_unknown_and_duplicate_symbols)
Sprawdza blokadę niezadeklarowanych symboli oraz prób nadpisania wpisu. ... ok
test_orchestrator_validates_minimum_alphabet (test_phase1_envelope.TestPhase1Envelope.test_orchestrator_validates_minimum_alphabet)
Sprawdza odrzucenie niekompletnego słownika przez LmtrivOrchestrator. ... ok
test_yaml_loader_populates_full_alphabet (test_phase1_envelope.TestPhase1Envelope.test_yaml_loader_populates_full_alphabet)
Weryfikuje poprawne wczytanie config/base_alphabet.yaml do SymbolDictionary. ... ok
test_combinator_identity_and_swap (test_phase2_parser.TestPhase2Parser.test_combinator_identity_and_swap)
Sprawdza redukcje kombinatorow DUP oraz SWAP. ... ok
test_quantifier_and_alpha_conversion (test_phase2_parser.TestPhase2Parser.test_quantifier_and_alpha_conversion)
Weryfikuje wiazanie kwantyfikatora i alfe przy kolizji nazw. ... ok
test_rejects_category_and_stack_errors (test_phase2_parser.TestPhase2Parser.test_rejects_category_and_stack_errors)
Weryfikuje odrzucenie bledow kategorii oraz pustego stosu. ... ok
test_definition_and_extensionality_directives (test_phase3_directives.TestPhase3Directives.test_definition_and_extensionality_directives)
Sprawdza Def oraz Ext wymagajace udowodnionej tezy uniwersalnej. ... ok
test_detachment_and_substitution_workflow (test_phase3_directives.TestPhase3Directives.test_detachment_and_substitution_workflow)
Sprawdza reguly Sub i Det na aksjomacie tozsamosci p p E @p Π. ... ok
test_distribution_over_equivalence (test_phase3_directives.TestPhase3Directives.test_distribution_over_equivalence)
Sprawdza regule Dis rozdzielania kwantyfikatora nad rownowaznoscia. ... ok
test_extensionality_rejects_unproven_or_non_universal_thesis (test_phase3_directives.TestPhase3Directives.test_extensionality_rejects_unproven_or_non_universal_thesis)
Sprawdza odrzucenie Ext, gdy przeslanka nie jest teza uniwersalna E. ... ok
test_blocks_numeric_leakage (test_phase4_semantics.TestPhase4Semantics.test_blocks_numeric_leakage)
Weryfikuje odrzucenie liczb zmiennoprzecinkowych (0.5) i spoza V, U, F. ... ok
test_sixteen_dot_gates_completeness (test_phase4_semantics.TestPhase4Semantics.test_sixteen_dot_gates_completeness)
Sprawdza obecnosc wszystkich 16 unikalnych sygnatur [2x2]. ... ok
test_wave_interference_and_derived_connectives (test_phase4_semantics.TestPhase4Semantics.test_wave_interference_and_derived_connectives)
Weryfikuje interferencje falowa S_int oraz tabele K, A, C_imp, B. ... ok
test_loads_full_ontology_and_mereology_schemas (test_phase5_axioms.TestPhase5Axioms.test_loads_full_ontology_and_mereology_schemas)
Weryfikuje wczytanie 8 wpisow Ontologii (=) i Mereologii (ing, zw, Kl). ... ok
test_loads_full_protothetic_a1_a4_and_d1_d9 (test_phase5_axioms.TestPhase5Axioms.test_loads_full_protothetic_a1_a4_and_d1_d9)
Weryfikuje wczytanie 13 wpisow Prototetyki (A1-A4, D1-D9) i dowod Det. ... ok
test_missing_axiom_file_raises_error (test_phase5_axioms.TestPhase5Axioms.test_missing_axiom_file_raises_error)
Sprawdza zgloszenie LmtrivError dla nieistniejacego pliku YAML. ... ok

----------------------------------------------------------------------
Ran 18 tests in 0.016s

OK


```

### **lmtriv-rpn$** `lmtriv -p config/axioms_protothetic.yaml`

```text
=== LMTRIV-RPN PROVE: config/axioms_protothetic.yaml (wpisy: 13) ===
  [000] (AXIOM) V
  [001] (AXIOM) p p E @p Π
  [002] (AXIOM) V B_V V E
  [003] (AXIOM) V F S_int U E
  [004] (Def) _def_arg_0 N _def_arg_0 F E E
  [005] (Def) _def_arg_0 I_op _def_arg_0 V E E
  [006] (Def) _def_arg_0 B_F _def_arg_0 N B_V E
  [007] (Def) _def_arg_0 _def_arg_1 K _def_arg_0 B_V _def_arg_1 B_V S_int B_V _def_arg_0 B_F _def_arg_1 B_F S_int B_V S_int E
  [008] (Def) _def_arg_0 _def_arg_1 A_alt _def_arg_0 N _def_arg_1 N K N E
  [009] (Def) _def_arg_0 _def_arg_1 C_imp _def_arg_0 _def_arg_0 _def_arg_1 K E E
  [010] (Def) _def_arg_0 _def_arg_1 B _def_arg_1 _def_arg_0 C_imp E
  [011] (Def) _def_arg_0 _def_arg_1 J _def_arg_0 _def_arg_1 E N E
  [012] (Def) _def_arg_0 _def_arg_1 X_bin _def_arg_0 _def_arg_1 A_alt N E

```

<!-- End of TEST_examples.md -->
