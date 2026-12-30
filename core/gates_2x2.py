# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: gates_2x2.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from dataclasses import dataclass
from typing import Dict, Tuple
from core.exceptions import SemanticLeakageError, UnknownSymbolError

@dataclass(frozen=True)
class DotGate2x2:
    """Reprezentacja bramki kropkowej Lesniewskiego [2x2] na sygnalach V, U, F."""

    symbol: str
    name: str
    dots: Tuple[bool, bool, bool, bool]

class LesniewskiGateBank2x2:
    """Bank 16 dwuwejsciowych bramek kropkowych Lesniewskiego [2x2]."""

    VALID_SIGNALS: Tuple[str, ...] = ("V", "U", "F")
    GATES: Dict[str, DotGate2x2] = {
        "V_2": DotGate2x2("V_2", "Verum", (True, True, True, True)),
        "F_2": DotGate2x2("F_2", "Falsum", (False, False, False, False)),
        "E": DotGate2x2("E", "Equivalence", (True, False, False, True)),
        "J": DotGate2x2("J", "Exclusion", (False, True, True, False)),
        "K": DotGate2x2("K", "Conjunction", (True, False, False, False)),
        "D": DotGate2x2("D", "Disjunction", (False, True, True, True)),
        "A": DotGate2x2("A", "Alternation", (True, True, True, False)),
        "X": DotGate2x2("X", "Binegation", (False, False, False, True)),
        "C_imp": DotGate2x2("C_imp", "Implication", (True, False, True, True)),
        "L": DotGate2x2("L", "LeftInhibition", (False, True, False, False)),
        "B": DotGate2x2("B", "Replication", (True, True, False, True)),
        "R": DotGate2x2("R", "RightInhibition", (False, False, True, False)),
        "I": DotGate2x2("I", "LeftProjection", (True, True, False, False)),
        "G": DotGate2x2("G", "LeftNegation", (False, False, True, True)),
        "H": DotGate2x2("H", "RightProjection", (True, False, True, False)),
        "M": DotGate2x2("M", "RightNegation", (False, True, False, True)),
    }

    @classmethod
    def get_gate(cls, symbol: str) -> DotGate2x2:
        """Zwraca konfiguracje 4-punktowa [2x2] wskazanej bramki."""
        if symbol not in cls.GATES:
            raise UnknownSymbolError(f"Nieznana bramka 2x2: '{symbol}'.", token=symbol)
        return cls.GATES[symbol]

    @classmethod
    def validate_signal(cls, signal: str) -> str:
        """Weryfikuje czystosc sygnalu wejsciowego (wylacznie V, U lub F)."""
        if signal not in cls.VALID_SIGNALS:
            raise SemanticLeakageError(f"Niedozwolony sygnal spoza V, U, F: '{signal}'.", token=str(signal))
        return signal


# End of gates_2x2.py
