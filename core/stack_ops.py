# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: stack_ops.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł lokalnych operacji kombinatorycznych na stosie RPN (DUP, SWAP, OVER, ROT, DROP)."""

from typing import List
from core.ast_nodes import InscriptionalNode
from core.exceptions import StackUnderflowError, UnknownSymbolError

class RpnStackCombinators:
    """Bezstanowa klasa wykonująca lokalne kombinatory na szczycie stosu AST.

    Ownership: AGENT-GEN
    """

    @classmethod
    def apply_combinator(cls, token: str, stack: List[InscriptionalNode]) -> None:
        """Modyfikuje stos AST zgodnie z lokalną regułą kombinatora."""
        if token == "DUP":
            cls._require(stack, 1, token)
            stack.append(stack[-1])
        elif token == "SWAP":
            cls._require(stack, 2, token)
            stack[-1], stack[-2] = stack[-2], stack[-1]
        elif token == "OVER":
            cls._require(stack, 2, token)
            stack.append(stack[-2])
        elif token == "ROT":
            cls._require(stack, 3, token)
            stack[-3], stack[-2], stack[-1] = stack[-2], stack[-1], stack[-3]
        elif token == "DROP":
            cls._require(stack, 1, token)
            stack.pop()
        else:
            raise UnknownSymbolError(f"Nieznany kombinator stosowy: '{token}'.", token=token)

    @staticmethod
    def _require(stack: List[InscriptionalNode], min_size: int, token: str) -> None:
        """Weryfikuje minimalną głębokość stosu przed wykonaniem operacji."""
        if len(stack) < min_size:
            raise StackUnderflowError(
                f"Kombinator '{token}' wymaga {min_size} elementów na stosie (jest {len(stack)}).",
                token=token,
            )

# End of stack_ops.py
