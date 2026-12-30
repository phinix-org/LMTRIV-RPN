# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: ast_nodes.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł niemutowalnych węzłów inskrypcyjnego drzewa składniowego (AST) oraz operacji alfa."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import FrozenSet, Tuple
from core.categories import AjdukiewiczCategory

class InscriptionalNode(ABC):
    """Abstrakcyjna klasa bazowa wszystkich węzłów drzewa RPN.

    Ownership: AGENT-GEN
    """

    @abstractmethod
    def category(self) -> AjdukiewiczCategory:
        """Zwraca kategorię semantyczną Ajdukiewicza reprezentowaną przez węzeł."""

    @abstractmethod
    def to_rpn(self) -> Tuple[str, ...]:
        """Serializuje poddrzewo z powrotem do krotki tokenów w zapisie RPN."""

    @abstractmethod
    def free_vars(self) -> FrozenSet[str]:
        """Zwraca zbiór nazw zmiennych wolnych występujących w poddrzewie."""

    @abstractmethod
    def substitute(self, var_name: str, replacement: "InscriptionalNode") -> "InscriptionalNode":
        """Wykonuje bezpieczne podstawienie za zmienną wolną (capture-avoiding)."""

@dataclass(frozen=True)
class AtomNode(InscriptionalNode):
    """Węzeł liścia reprezentujący pojedynczą stałą lub zmienną ze słownika.

    Ownership: AGENT-GEN
    """

    token: str
    node_category: AjdukiewiczCategory
    is_variable: bool = False

    def category(self) -> AjdukiewiczCategory:
        """Zwraca przypisaną kategorię atomową."""
        return self.node_category

    def to_rpn(self) -> Tuple[str, ...]:
        """Zwraca jednoelementową krotkę z tokenem atomu."""
        return (self.token,)

    def free_vars(self) -> FrozenSet[str]:
        """Zwraca nazwę zmiennej, jeśli atom jest zmienną."""
        return frozenset({self.token}) if self.is_variable else frozenset()

    def substitute(self, var_name: str, replacement: InscriptionalNode) -> InscriptionalNode:
        """Zastępuje zmienną dopasowaną po nazwie lub zwraca niezmieniony atom."""
        if self.is_variable and self.token == var_name:
            return replacement
        return self

@dataclass(frozen=True)
class AppNode(InscriptionalNode):
    """Węzeł aplikacji funktora do krotki podwyrażeń (argumentów ze stosu).

    Ownership: AGENT-GEN
    """

    functor_token: str
    functor_category: AjdukiewiczCategory
    args: Tuple[InscriptionalNode, ...]

    def category(self) -> AjdukiewiczCategory:
        """Oblicza zredukowaną kategorię wynikową funktora."""
        arg_cats: Tuple[AjdukiewiczCategory, ...] = tuple(arg.category() for arg in self.args)
        return self.functor_category.apply(arg_cats)

    def to_rpn(self) -> Tuple[str, ...]:
        """Składa tokeny argumentów od lewej do prawej, kończąc symbolem funktora."""
        tokens: Tuple[str, ...] = ()
        for arg in self.args:
            tokens = tokens + arg.to_rpn()
        return tokens + (self.functor_token,)

    def free_vars(self) -> FrozenSet[str]:
        """Sumuje zbiory zmiennych wolnych ze wszystkich argumentów."""
        result: FrozenSet[str] = frozenset()
        for arg in self.args:
            result = result | arg.free_vars()
        return result

    def substitute(self, var_name: str, replacement: InscriptionalNode) -> InscriptionalNode:
        """Propaguje podstawienie rekurencyjnie na wszystkie argumenty funktora."""
        new_args: Tuple[InscriptionalNode, ...] = tuple(
            arg.substitute(var_name, replacement) for arg in self.args
        )
        return AppNode(self.functor_token, self.functor_category, new_args)

@dataclass(frozen=True)
class ForallNode(InscriptionalNode):
    """Węzeł kwantyfikacji ogólnej Leśniewskiego (w RPN: <body> @<var> Π).

    Ownership: AGENT-GEN
    """

    bound_var: str
    body: InscriptionalNode

    def category(self) -> AjdukiewiczCategory:
        """Kwantyfikator ogólny zawsze zwraca kategorię zdaniową 's'."""
        return AjdukiewiczCategory.sentence()

    def to_rpn(self) -> Tuple[str, ...]:
        """Serializuje ciało formuły oraz sufiks wiążący @<var> Π."""
        return self.body.to_rpn() + (f"@{self.bound_var}", "Π")

    def free_vars(self) -> FrozenSet[str]:
        """Usuwa zmienną związaną ze zbioru zmiennych wolnych ciała."""
        return self.body.free_vars() - frozenset({self.bound_var})

    def substitute(self, var_name: str, replacement: InscriptionalNode) -> InscriptionalNode:
        """Zatrzymuje podstawienie dla zmiennej związanej lub wymusza alfa-konwersję."""
        if var_name == self.bound_var:
            return self
        if self.bound_var in replacement.free_vars():
            fresh_var: str = f"{self.bound_var}_alpha"
            renamed_body: InscriptionalNode = self.body.substitute(
                self.bound_var,
                AtomNode(fresh_var, AjdukiewiczCategory.sentence(), is_variable=True),
            )
            return ForallNode(fresh_var, renamed_body.substitute(var_name, replacement))
        return ForallNode(self.bound_var, self.body.substitute(var_name, replacement))

# End of ast_nodes.py
