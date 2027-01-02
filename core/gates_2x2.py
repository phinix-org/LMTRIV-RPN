# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: gates_2x2.py
# Version: 0.2.0
# Created: 2026-12-30
# Last Modified: 2027-01-02
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from dataclasses import dataclass
from typing import Dict, Tuple
from core.exceptions import SemanticLeakageError, UnknownSymbolError

@dataclass(frozen=True)
class DotGate2x2:
    """Reprezentacja bramki kropkowej Lesniewskiego [2x2] na sygnalach V, U, F."""

    symbol: str
    name: str
    dots: Tuple[str, str, str, str]
    # dots: Tuple[bool, bool, bool, bool]

class LesniewskiGateBank2x2:
    """Bank 16 dwuwejsciowych bramek kropkowych Lesniewskiego [2x2]."""

    VALID_SIGNALS: Tuple[str, ...] = ("V", "U", "F")
    GATES: Dict[str, DotGate2x2] = {
        "V_2": DotGate2x2("V_2", "Verum", ("V", "V", "V", "V")),
        "F_2": DotGate2x2("F_2", "Falsum", ("F", "F", "F", "F")),
        "E": DotGate2x2("E", "Equivalence", ("V", "F", "F", "V")),
        "J": DotGate2x2("J", "Exclusion", ("F", "V", "V", "F")),
        "K": DotGate2x2("K", "Conjunction", ("V", "F", "F", "F")),
        "D": DotGate2x2("D", "Disjunction", ("F", "V", "V", "V")),
        "A": DotGate2x2("A", "Alternation", ("V", "V", "V", "F")),
        "X": DotGate2x2("X", "Binegation", ("F", "F", "F", "V")),
        "C_imp": DotGate2x2("C_imp", "Implication", ("V", "F", "V", "V")),
        "L": DotGate2x2("L", "LeftInhibition", ("F", "V", "F", "F")),
        "B": DotGate2x2("B", "Replication", ("V", "V", "F", "V")),
        "R": DotGate2x2("R", "RightInhibition", ("F", "F", "V", "F")),
        "I": DotGate2x2("I", "LeftProjection", ("V", "V", "F", "F")),
        "G": DotGate2x2("G", "LeftNegation", ("F", "F", "V", "V")),
        "H": DotGate2x2("H", "RightProjection", ("V", "F", "V", "F")),
        "M": DotGate2x2("M", "RightNegation", ("F", "V", "F", "V")),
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
