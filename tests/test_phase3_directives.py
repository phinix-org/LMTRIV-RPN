# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase3_directives.py
# Version: 0.2.0
# Created: 2026-12-30
# Last Modified: 2027-01-02
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Testy jednostkowe Zeszytu Tez oraz pieciu dyrektyw dowodowych Lesniewskiego."""

import unittest
from pathlib import Path
from core.dictionary import SymbolDictionary
from core.directive_def import LesniewskiDefDirective
from core.directive_ext import LesniewskiExtDirective
from core.directives_core import LesniewskiCoreDirectives
from core.exceptions import DirectiveViolationError
from core.notebook import ProofNotebook
from sandbox.yaml_loader import YamlConfigLoader

class TestPhase3Directives(unittest.TestCase):
    """Weryfikuje ProofNotebook oraz dyrektywy Det, Sub, Dis, Def i Ext."""

    def setUp(self) -> None:
        self.dictionary: SymbolDictionary = SymbolDictionary()
        YamlConfigLoader(Path("config/base_alphabet.yaml")).load_into(self.dictionary)
        self.notebook: ProofNotebook = ProofNotebook()
        self.core: LesniewskiCoreDirectives = LesniewskiCoreDirectives(self.dictionary, self.notebook)
        self.def_dir: LesniewskiDefDirective = LesniewskiDefDirective(self.dictionary, self.notebook)
        self.ext_dir: LesniewskiExtDirective = LesniewskiExtDirective(self.dictionary, self.notebook)

    def test_detachment_and_substitution_workflow(self) -> None:
        """Sprawdza reguly Sub i Det na aksjomacie tozsamosci p p E @p Π."""
        ax_id = self.core.assert_axiom(["p", "p", "E", "@p", "Π"])
        ax_v = self.core.assert_axiom(["V"])
        sub_v = self.core.rule_sub(ax_id.index, "p", ["V"])
        det_v = self.core.rule_det(ax_v.index, sub_v.index)
        self.assertEqual(det_v.ast.to_rpn(), ("V",))

    def test_distribution_over_equivalence(self) -> None:
        """Sprawdza regule Dis rozdzielania kwantyfikatora nad rownowaznoscia."""
        forall_eq = self.core.assert_axiom(["p", "p", "E", "@p", "Π"])
        dis_entry = self.core.rule_dis(forall_eq.index)
        self.assertEqual(dis_entry.ast.to_rpn(), ("p", "@p", "Π", "p", "@p", "Π", "E"))

    def test_definition_and_extensionality_directives(self) -> None:
        """Sprawdza Def oraz Ext wymagajace udowodnionej tezy uniwersalnej."""
        self.def_dir.apply_def("N", ["F", "E"], "s/s")
        self.def_dir.apply_def("N_alias", ["F", "E"], "s/s")
        univ_eq = self.core.assert_axiom(["p", "N", "p", "N_alias", "E", "@p", "Π"])
        ext_entry = self.ext_dir.apply_ext(univ_eq.index)
        self.assertEqual(ext_entry.ast.to_rpn(), ("N", "N_alias", "E"))

    def test_extensionality_rejects_unproven_or_non_universal_thesis(self) -> None:
        """Sprawdza odrzucenie Ext, gdy przeslanka nie jest teza uniwersalna E."""
        self.def_dir.apply_def("N", ["F", "E"], "s/s")
        ax_v = self.core.assert_axiom(["V"])
        with self.assertRaises(DirectiveViolationError):
            self.ext_dir.apply_ext(ax_v.index)

# End of test_phase3_directives.py
