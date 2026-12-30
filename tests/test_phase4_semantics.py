# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase4_semantics.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

import unittest
from core.exceptions import SemanticLeakageError, UnknownSymbolError
from core.gates_2x2 import LesniewskiGateBank2x2
from core.oracle_l3 import TernaryOracleL3

class TestPhase4Semantics(unittest.TestCase):
    """Testy jednostkowe 16 bramek kropkowych [2x2] i audytora trynarnego."""

    def test_sixteen_dot_gates_completeness(self) -> None:
        """Sprawdza obecnosc wszystkich 16 unikalnych sygnatur [2x2]."""
        self.assertEqual(len(LesniewskiGateBank2x2.GATES), 16)
        signatures = {gate.dots for gate in LesniewskiGateBank2x2.GATES.values()}
        self.assertEqual(len(signatures), 16)
        with self.assertRaises(UnknownSymbolError):
            LesniewskiGateBank2x2.get_gate("UNKNOWN_GATE")

    def test_wave_interference_and_derived_connectives(self) -> None:
        """Weryfikuje interferencje falowa S_int oraz tabele K, A, C_imp, B."""
        self.assertEqual(TernaryOracleL3.eval_binary("S_int", "V", "F"), "U")
        self.assertEqual(TernaryOracleL3.eval_binary("K", "V", "U"), "U")
        self.assertEqual(TernaryOracleL3.eval_binary("K", "F", "U"), "F")
        self.assertEqual(TernaryOracleL3.eval_binary("A", "V", "U"), "V")
        self.assertEqual(TernaryOracleL3.eval_binary("C_imp", "U", "U"), "V")
        self.assertEqual(TernaryOracleL3.eval_binary("B", "F", "V"), "F")

    def test_blocks_numeric_leakage(self) -> None:
        """Weryfikuje odrzucenie liczb zmiennoprzecinkowych (0.5) i spoza V, U, F."""
        with self.assertRaises(SemanticLeakageError):
            TernaryOracleL3.eval_unary("N", "0.5")
        with self.assertRaises(SemanticLeakageError):
            TernaryOracleL3.eval_binary("E", "V", "1")


# End of test_phase4_semantics.py
