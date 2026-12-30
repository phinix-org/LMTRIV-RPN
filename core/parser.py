# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: parsers.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import List, Tuple
from core.ast_nodes import AppNode, AtomNode, InscriptionalNode
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary, SymbolEntry, SymbolRole
from core.exceptions import CategoryMismatchError, StackUnderflowError
from core.quantifier_ops import RpnQuantifierBinder
from core.stack_ops import RpnStackCombinators

class RpnParser:
    """Deterministyczny parser strumienia tokenów RPN do drzewa AST."""

    def __init__(self, dictionary: SymbolDictionary) -> None:
        """Inicjalizuje parser zamkniętym słownikiem symboli."""
        self.dictionary: SymbolDictionary = dictionary

    def parse(self, tokens: List[str]) -> InscriptionalNode:
        """Przekształca listę tokenów RPN w pojedynczy korzeń drzewa AST."""
        stack: List[InscriptionalNode] = []
        idx: int = 0
        while idx < len(tokens):
            tok: str = tokens[idx].strip()
            if tok.startswith("@"):
                if idx + 1 >= len(tokens) or tokens[idx + 1].strip() != "Π":
                    raise CategoryMismatchError("Po wiazaniu zmiennej musi wystapic kwantyfikator.", token=tok)
                RpnQuantifierBinder.bind_universal(tok, stack, self.dictionary)
                idx += 2
                continue
            self._process_token(tok, stack)
            idx += 1
        if len(stack) != 1:
            raise CategoryMismatchError(f"Niezredukowany stos RPN (elementy: {len(stack)}).")
        return stack[0]

    def _process_token(self, tok: str, stack: List[InscriptionalNode]) -> None:
        """Przetwarza pojedynczy token na stosie AST."""
        entry: SymbolEntry = self.dictionary.get(tok)
        if entry.role == SymbolRole.COMBINATOR:
            RpnStackCombinators.apply_combinator(tok, stack)
        elif entry.role in (SymbolRole.CONSTANT, SymbolRole.VARIABLE):
            if entry.category is None:
                raise CategoryMismatchError("Brak kategorii dla atomu.", token=tok)
            stack.append(AtomNode(tok, entry.category, is_variable=(entry.role == SymbolRole.VARIABLE)))
        elif entry.role in (SymbolRole.PRIMITIVE_FUNCTOR, SymbolRole.DEFINED_FUNCTOR):
            self._apply_functor(entry, stack)
        else:
            raise CategoryMismatchError("Nieprawidlowe uzycie kwantyfikatora.", token=tok)

    def _apply_functor(self, entry: SymbolEntry, stack: List[InscriptionalNode]) -> None:
        """Zdejmuje argumenty ze stosu i buduje wezel aplikacji funktora."""
        cat: AjdukiewiczCategory | None = entry.category
        if cat is None or cat.is_atomic():
            raise CategoryMismatchError("Funktor wymaga kategorii funktorowej.", token=entry.token)
        arity: int = cat.arity()
        if len(stack) < arity:
            raise StackUnderflowError("Za malo argumentow na stosie dla funktora.", token=entry.token)
        args: Tuple[InscriptionalNode, ...] = tuple(stack[-arity:])
        del stack[-arity:]
        node: AppNode = AppNode(entry.token, cat, args)
        node.category()
        stack.append(node)

# End of parser.py
