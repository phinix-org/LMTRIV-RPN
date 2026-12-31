# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase5_axioms.py
# Version: 0.2.1
# Created: 2026-12-31
# Last Modified: 2026-12-31
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

import unittest
from pathlib import Path
from core.dictionary import SymbolDictionary
from core.directives_core import LesniewskiCoreDirectives
from core.exceptions import LmtrivError
from core.notebook import ProofNotebook
from sandbox.axiom_loader import YamlAxiomLoader
from sandbox.yaml_loader import YamlConfigLoader

class TestPhase5Axioms(unittest.TestCase):
    """Testy jednostkowe deklaratywnych baz Prototetyki, Ontologii i Mereologii."""

    def setUp(self) -> None:
        self.dictionary: SymbolDictionary = SymbolDictionary()
        YamlConfigLoader(Path("config/base_alphabet.yaml")).load_into(self.dictionary)
        self.notebook: ProofNotebook = ProofNotebook()

    def test_loads_full_protothetic_a1_a4_and_d1_d9(self) -> None:
        """Weryfikuje wczytanie 13 wpisow Prototetyki (A1-A4, D1-D9) i dowod Det."""
        loader: YamlAxiomLoader = YamlAxiomLoader(Path("config/axioms_protothetic.yaml"))
        count: int = loader.load_into(self.dictionary, self.notebook)
        self.assertEqual(count, 13)
        for sym in ("N", "I_op", "B_F", "K", "A_alt", "C_imp", "B", "J", "X_bin"):
            self.assertTrue(self.dictionary.contains(sym))
        core: LesniewskiCoreDirectives = LesniewskiCoreDirectives(self.dictionary, self.notebook)
        sub_entry = core.rule_sub(1, "p", ["V"])
        det_entry = core.rule_det(0, sub_entry.index)
        self.assertEqual(det_entry.ast.to_rpn(), ("V",))

    def test_loads_full_ontology_and_mereology_schemas(self) -> None:
        """Weryfikuje wczytanie 8 wpisow Ontologii (=) i Mereologii (ing, zw, Kl)."""
        YamlAxiomLoader(Path("config/axioms_protothetic.yaml")).load_into(self.dictionary, self.notebook)
        loader: YamlAxiomLoader = YamlAxiomLoader(Path("config/axioms_ontology_mereo.yaml"))
        count: int = loader.load_into(self.dictionary, self.notebook)
        self.assertEqual(count, 8)
        for sym in ("=", "ing", "zw", "Kl"):
            self.assertEqual(str(self.dictionary.get(sym).category), "s/(n,n)")

    def test_missing_axiom_file_raises_error(self) -> None:
        """Sprawdza zgloszenie LmtrivError dla nieistniejacego pliku YAML."""
        with self.assertRaises(LmtrivError):
            YamlAxiomLoader(Path("config/nonexistent.yaml")).load_into(self.dictionary, self.notebook)



# End of test_phase5_axioms.py
