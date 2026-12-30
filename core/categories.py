# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: categories.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł implementujący rachunek kategorii semantycznych Kazimierza Ajdukiewicza."""

from dataclasses import dataclass
from typing import List, Optional, Tuple
from core.exceptions import CategoryMismatchError


@dataclass(frozen=True)
class AjdukiewiczCategory:
    """Niemutowalna reprezentacja kategorii atomowej ('s', 'n') lub funktorowej res/(args).

    Ownership: AGENT-GEN
    """

    result: Optional["AjdukiewiczCategory"] = None
    args: Tuple["AjdukiewiczCategory", ...] = ()
    atom: str = ""

    def is_atomic(self) -> bool:
        """Zwraca True, jeśli kategoria jest kategorią podstawową ('s' lub 'n')."""
        return self.atom != "" and self.result is None and len(self.args) == 0

    def arity(self) -> int:
        """Zwraca liczbę argumentów przyjmowanych przez funktor (0 dla kategorii atomowej)."""
        return len(self.args)

    def apply(self, given_args: Tuple["AjdukiewiczCategory", ...]) -> "AjdukiewiczCategory":
        """Redukuje ułamek funktorowy po podaniu krotki argumentów ze szczytu stosu."""
        if self.is_atomic():
            raise CategoryMismatchError(f"Kategoria atomowa '{self.atom}' nie przyjmuje argumentów.")
        if given_args != self.args:
            expected_str: str = ", ".join(str(a) for a in self.args)
            given_str: str = ", ".join(str(g) for g in given_args)
            raise CategoryMismatchError(
                f"Niezgodność kategorii: oczekiwano ({expected_str}), otrzymano ({given_str})."
            )
        if self.result is None:
            raise CategoryMismatchError("Uszkodzona definicja kategorii wynikowej.")
        return self.result

    def __str__(self) -> str:
        """Zwraca kanoniczny zapis ułamkowy Ajdukiewicza (np. 's', 'n', 's/(s,s)')."""
        if self.is_atomic():
            return self.atom
        args_joined: str = ",".join(str(a) for a in self.args)
        return f"{self.result}/({args_joined})"

    @classmethod
    def sentence(cls) -> "AjdukiewiczCategory":
        """Tworzy podstawową kategorię zdaniową 's'."""
        return cls(atom="s")

    @classmethod
    def name(cls) -> "AjdukiewiczCategory":
        """Tworzy podstawową kategorię nazwową 'n' (konkret / ingrediens)."""
        return cls(atom="n")

    @classmethod
    def functor(
        cls,
        result: "AjdukiewiczCategory",
        args: Tuple["AjdukiewiczCategory", ...],
    ) -> "AjdukiewiczCategory":
        """Tworzy kategorię funktorową postaci result/(arg_1, ..., arg_k)."""
        if len(args) == 0:
            raise CategoryMismatchError("Kategoria funktorowa musi posiadać co najmniej jeden argument.")
        return cls(result=result, args=args, atom="")

    @classmethod
    def from_notation(cls, notation: str) -> "AjdukiewiczCategory":
        """Parsuje zapis tekstowy kategorii (np. 's', 'n', 's/s', 's/(s,s)', 's/(n,n)')."""
        clean: str = notation.strip()
        if clean in ("s", "n"):
            return cls(atom=clean)
        slash_idx: int = cls._find_top_level_slash(clean)
        if slash_idx == -1:
            raise CategoryMismatchError(f"Nieprawidłowa notacja kategorii: '{notation}'.", token=clean)
        res_part: str = clean[:slash_idx].strip()
        arg_part: str = clean[slash_idx + 1 :].strip()
        if arg_part.startswith("(") and arg_part.endswith(")"):
            arg_part = arg_part[1:-1].strip()
        raw_items: List[str] = cls._split_top_level_commas(arg_part)
        parsed_args: Tuple[AjdukiewiczCategory, ...] = tuple(
            cls.from_notation(item) for item in raw_items if item.strip()
        )
        return cls.functor(cls.from_notation(res_part), parsed_args)

    @staticmethod
    def _find_top_level_slash(text: str) -> int:
        """Wyszukuje indeks głównej kreski ułamkowej poza nawiasami."""
        depth: int = 0
        for idx, ch in enumerate(text):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "/" and depth == 0:
                return idx
        return -1

    @staticmethod
    def _split_top_level_commas(text: str) -> List[str]:
        """Dzieli listę argumentów po przecinkach na zerowym poziomie zagnieżdżenia nawiasów."""
        parts: List[str] = []
        depth: int = 0
        start: int = 0
        for idx, ch in enumerate(text):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            elif ch == "," and depth == 0:
                parts.append(text[start:idx])
                start = idx + 1
        parts.append(text[start:])
        return parts


# End of categories.py
