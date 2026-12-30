# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase2_parser.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

import unittest
from pathlib import Path
from core.ast_nodes import AtomNode
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary
from core.exceptions import CategoryMismatchError, StackUnderflowError
from core.parser import RpnParser
from sandbox.yaml_loader import YamlConfigLoader

class TestPhase2Parser(unittest.TestCase):
    """Testy jednostkowe parsera RPN, kombinatorow i higieny zmiennych."""

    def setUp(self) -> None:
        self.dictionary: SymbolDictionary = SymbolDictionary()
        YamlConfigLoader(Path("config/base_alphabet.yaml")).load_into(self.dictionary)
        self.parser: RpnParser = RpnParser(self.dictionary)

    def test_combinator_identity_and_swap(self) -> None:
        """Sprawdza redukcje kombinatorow DUP oraz SWAP."""
        node_dup = self.parser.parse(["p", "DUP", "E"])
        self.assertEqual(node_dup.to_rpn(), ("p", "p", "E"))
        node_swap = self.parser.parse(["p", "q", "SWAP", "E"])
        self.assertEqual(node_swap.to_rpn(), ("q", "p", "E"))

    def test_quantifier_and_alpha_conversion(self) -> None:
        """Weryfikuje wiazanie kwantyfikatora i alfe przy kolizji nazw."""
        formula = self.parser.parse(["p", "q", "E", "@p", "Π"])
        self.assertEqual(formula.free_vars(), frozenset({"q"}))
        replacement = AtomNode("p", AjdukiewiczCategory.sentence(), is_variable=True)
        renamed = formula.substitute("q", replacement)
        self.assertIn("p_alpha", renamed.to_rpn())

    def test_rejects_category_and_stack_errors(self) -> None:
        """Weryfikuje odrzucenie bledow kategorii oraz pustego stosu."""
        with self.assertRaises(CategoryMismatchError):
            self.parser.parse(["A", "p", "E"])
        with self.assertRaises(StackUnderflowError):
            self.parser.parse(["DUP"])

# End of test_phase2_parser.py
