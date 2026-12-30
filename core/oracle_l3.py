# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: oracle_l3.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import Dict, Tuple
from core.exceptions import UnknownSymbolError
from core.gates_2x2 import LesniewskiGateBank2x2

class TernaryOracleL3:
    """Niezalezny audytor tabel prawdy V, U, F (bez arytmetyki i liczb)."""

    E_TABLE: Dict[Tuple[str, str], str] = {
        ("V", "V"): "V", ("V", "U"): "U", ("V", "F"): "F",
        ("U", "V"): "U", ("U", "U"): "V", ("U", "F"): "U",
        ("F", "V"): "F", ("F", "U"): "U", ("F", "F"): "V",
    }
    BV_TABLE: Dict[str, str] = {"V": "V", "U": "F", "F": "F"}
    SINT_TABLE: Dict[Tuple[str, str], str] = {
        ("V", "V"): "V", ("V", "U"): "U", ("V", "F"): "U",
        ("U", "V"): "U", ("U", "U"): "U", ("U", "F"): "U",
        ("F", "V"): "U", ("F", "U"): "U", ("F", "F"): "F",
    }

    @classmethod
    def eval_unary(cls, op: str, a: str) -> str:
        """Ewaluuje pierwotny lub zdefiniowany funktor jednoargumentowy."""
        sig_a: str = LesniewskiGateBank2x2.validate_signal(a)
        if op == "B_V":
            return cls.BV_TABLE[sig_a]
        if op == "N":
            return cls.E_TABLE[(sig_a, "F")]
        raise UnknownSymbolError(f"Nieznany operator unarny w audytorze: '{op}'.", token=op)

    @classmethod
    def eval_binary(cls, op: str, a: str, b: str) -> str:
        """Ewaluuje operator binarny (E, S_int, K, A, C_imp, B) na sygnalach V, U, F."""
        sig_a: str = LesniewskiGateBank2x2.validate_signal(a)
        sig_b: str = LesniewskiGateBank2x2.validate_signal(b)
        if op == "E":
            return cls.E_TABLE[(sig_a, sig_b)]
        if op == "S_int":
            return cls.SINT_TABLE[(sig_a, sig_b)]
        if op == "K":
            v1: str = cls.eval_unary("B_V", cls.eval_binary("S_int", cls.eval_unary("B_V", sig_a), cls.eval_unary("B_V", sig_b)))
            nf_a: str = cls.eval_unary("N", cls.eval_unary("B_V", cls.eval_unary("N", sig_a)))
            nf_b: str = cls.eval_unary("N", cls.eval_unary("B_V", cls.eval_unary("N", sig_b)))
            v2: str = cls.eval_unary("B_V", cls.eval_binary("S_int", nf_a, nf_b))
            return cls.eval_binary("S_int", v1, v2)
        if op == "A":
            return cls.eval_unary("N", cls.eval_binary("K", cls.eval_unary("N", sig_a), cls.eval_unary("N", sig_b)))
        if op == "C_imp":
            return cls.eval_binary("E", sig_a, cls.eval_binary("K", sig_a, sig_b))
        if op == "B":
            return cls.eval_binary("C_imp", sig_b, sig_a)
        raise UnknownSymbolError(f"Nieznany operator binarny w audytorze: '{op}'.", token=op)


# End of oracle_l3.py
