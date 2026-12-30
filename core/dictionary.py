# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: dictionary.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł implementujący zamknięty słownik symboli i zmiennych LMTRIV-RPN."""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional, Tuple
from core.categories import AjdukiewiczCategory
from core.exceptions import SymbolAlreadyExistsError, UnknownSymbolError


class SymbolRole(Enum):
    """Dozwolone role syntaktyczne tokenów w rejestrze inskrypcyjnym.

    Ownership: AGENT-GEN
    """

    CONSTANT = "constant"
    VARIABLE = "variable"
    PRIMITIVE_FUNCTOR = "primitive_functor"
    DEFINED_FUNCTOR = "defined_functor"
    COMBINATOR = "combinator"
    QUANTIFIER = "quantifier"


@dataclass(frozen=True)
class SymbolEntry:
    """Niemutowalny wpis opisujący pojedynczą zarejestrowaną inskrypcję.

    Ownership: AGENT-GEN
    """

    token: str
    role: SymbolRole
    category: Optional[AjdukiewiczCategory]
    definition: Tuple[str, ...] = ()
    description: str = ""


class SymbolDictionary:
    """Zamknięty słownik symboli wymuszający brak niezadeklarowanych zmiennych i tokenów.

    Ownership: AGENT-GEN
    """

    def __init__(self) -> None:
        """Inicjalizuje pusty rejestr symboli (wypełniany przez loader lub dyrektywę Def)."""
        self._entries: Dict[str, SymbolEntry] = {}

    def register(
        self,
        token: str,
        role: SymbolRole,
        category: Optional[AjdukiewiczCategory],
        definition: Tuple[str, ...] = (),
        description: str = "",
    ) -> SymbolEntry:
        """Rejestruje nowy symbol; odrzuca duplikaty wyjątkiem SymbolAlreadyExistsError."""
        clean_token: str = token.strip()
        if not clean_token:
            raise UnknownSymbolError("Pusty token nie może zostać zarejestrowany w słowniku.")
        if clean_token in self._entries:
            raise SymbolAlreadyExistsError(
                f"Symbol '{clean_token}' jest już zarejestrowany i nie może być nadpisany.",
                token=clean_token,
            )
        entry: SymbolEntry = SymbolEntry(
            token=clean_token,
            role=role,
            category=category,
            definition=definition,
            description=description,
        )
        self._entries[clean_token] = entry
        return entry

    def get(self, token: str) -> SymbolEntry:
        """Pobiera wpis ze słownika lub rzuca UnknownSymbolError dla nieznanego tokenu."""
        if token not in self._entries:
            raise UnknownSymbolError(
                f"Niezadeklarowany symbol spoza słownika: '{token}'.",
                token=token,
            )
        return self._entries[token]

    def contains(self, token: str) -> bool:
        """Sprawdza, czy dany token znajduje się w zamkniętym słowniku."""
        return token in self._entries

    def list_by_role(self, role: SymbolRole) -> List[SymbolEntry]:
        """Zwraca listę wszystkich zarejestrowanych wpisów o wskazanej roli."""
        return [entry for entry in self._entries.values() if entry.role == role]

    def total_count(self) -> int:
        """Zwraca całkowitą liczbę zarejestrowanych inskrypcji w słowniku."""
        return len(self._entries)


# End of dictionary.py

