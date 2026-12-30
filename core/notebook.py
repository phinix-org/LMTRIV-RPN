# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: notebook.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from dataclasses import dataclass
from typing import List, Tuple
from core.ast_nodes import InscriptionalNode
from core.exceptions import CategoryMismatchError, DirectiveViolationError

@dataclass(frozen=True)
class ThesisEntry:
    """Niemutowalny wpis udowodnionej tezy w Zeszycie Lesniewskiego."""

    index: int
    ast: InscriptionalNode
    rule: str
    premises: Tuple[int, ...] = ()

class ProofNotebook:
    """Rejestr zweryfikowanych tez (Zeszyt) dopisujacy wylacznie zdania kategorii s."""

    def __init__(self) -> None:
        self._theses: List[ThesisEntry] = []

    def append_thesis(
        self,
        ast: InscriptionalNode,
        rule: str,
        premises: Tuple[int, ...] = (),
    ) -> ThesisEntry:
        """Waliduje kategorie zdaniowa s i dopisuje nowa teze na koniec Zeszytu."""
        if str(ast.category()) != "s":
            raise CategoryMismatchError("Zeszyt przyjmuje wylacznie zdania kategorii s.")
        entry: ThesisEntry = ThesisEntry(
            index=len(self._theses),
            ast=ast,
            rule=rule,
            premises=premises,
        )
        self._theses.append(entry)
        return entry

    def get(self, index: int) -> ThesisEntry:
        """Pobiera teze po indeksie lub rzuca DirectiveViolationError."""
        if index < 0 or index >= len(self._theses):
            raise DirectiveViolationError(f"Brak tezy o indeksie {index} w Zeszycie.")
        return self._theses[index]

    def count(self) -> int:
        """Zwraca liczbe zweryfikowanych tez w Zeszycie."""
        return len(self._theses)

    def all_entries(self) -> List[ThesisEntry]:
        """Zwraca plytka kopie listy wszystkich wpisow Zeszytu."""
        return list(self._theses)

# End of notebook.py
