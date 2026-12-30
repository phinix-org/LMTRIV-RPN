# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase3_directives.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

import unittest
from pathlib import Path
from core.dictionary import SymbolDictionary
from core.directive_def import LesniewskiDefDirective
from core.directive_ext import LesniewskiExtDirective
from core.directives_core import LesniewskiCoreDirectives
from core.notebook import ProofNotebook
from sandbox.yaml_loader import YamlConfigLoader

class TestPhase3Directives(unittest.TestCase):
    """Testy jednostkowe pieciu dyrektyw Lesniewskiego."""

    def setUp(self) -> None:
        self.dictionary: SymbolDictionary = SymbolDictionary()
        YamlConfigLoader(Path("config/base_alphabet.yaml")).load_into(self.dictionary)
        self.notebook: ProofNotebook = ProofNotebook()
        self.core: LesniewskiCoreDirectives = LesniewskiCoreDirectives(self.dictionary, self.notebook)

    def test_sub_and_det_derivation(self) -> None:
        """Weryfikuje Podstawianie (Sub) oraz Odrywanie (Det)."""
        t0 = self.core.assert_axiom(["V"])
        t1 = self.core.assert_axiom(["p", "p", "E", "@p", "Π"])
        t2 = self.core.rule_sub(t1.index, "p", ["V"])
        t3 = self.core.rule_det(t0.index, t2.index)
        self.assertEqual(t3.ast.to_rpn(), ("V",))

    def test_dis_def_and_ext_directives(self) -> None:
        """Weryfikuje Rozdzielanie (Dis), Definicje (Def) oraz Ekstensjonalnosc (Ext)."""
        t0 = self.core.assert_axiom(["p", "p", "E", "@p", "Π"])
        t_dis = self.core.rule_dis(t0.index)
        self.assertEqual(t_dis.rule, "Dis")
        def_dir = LesniewskiDefDirective(self.dictionary, self.notebook)
        t_def = def_dir.apply_def("N", ["F", "E"], "s/s")
        self.assertEqual(t_def.rule, "Def")
        ext_dir = LesniewskiExtDirective(self.dictionary, self.notebook)
        t_ext = ext_dir.apply_ext("N", "B_V")
        self.assertEqual(t_ext.rule, "Ext")

# End of test_phase3_directives.py
