# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: quantifier_ops.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import List
from core.ast_nodes import ForallNode, InscriptionalNode
from core.dictionary import SymbolDictionary, SymbolRole
from core.exceptions import CategoryMismatchError, StackUnderflowError

class RpnQuantifierBinder:
    """Wiąże zmienną na szczycie stosu AST dla kwantyfikatora ogólnego."""

    @classmethod
    def bind_universal(
        cls,
        binder_token: str,
        stack: List[InscriptionalNode],
        dictionary: SymbolDictionary,
    ) -> None:
        """Zdejmuje ciało formuły i buduje węzeł kwantyfikacji ogólnej."""
        if len(stack) == 0:
            raise StackUnderflowError("Brak formuły przed kwantyfikatorem.", token="Π")
        var_name: str = binder_token[1:]
        entry = dictionary.get(var_name)
        if entry.role != SymbolRole.VARIABLE:
            raise CategoryMismatchError("Wiązanie dotyczy tylko zmiennej.", token=var_name)
        body: InscriptionalNode = stack.pop()
        if str(body.category()) != "s":
            raise CategoryMismatchError("Ciało kwantyfikatora musi mieć kategorię s.", token="Π")
        stack.append(ForallNode(bound_var=var_name, body=body))

# End of quantifier_ops.py
