# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: orchestrator.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł głównego orkiestratora sesji dowodowej LMTRIV-RPN (bez operacji I/O)."""

from dataclasses import dataclass
from typing import Dict, List, Optional
from core.dictionary import SymbolDictionary, SymbolRole
from core.exceptions import LmtrivError


@dataclass(frozen=True)
class SessionSnapshot:
    """Niemutowalna migawka stanu sesji weryfikatora LMTRIV-RPN.

    Ownership: AGENT-GEN
    """

    session_id: str
    total_symbols: int
    role_breakdown: Dict[str, int]
    executed_steps: int
    last_status: str


class LmtrivOrchestrator:
    """Główny koordynator przepływu pracy pomiędzy słownikiem, parserem i jądrem.

    Ownership: AGENT-GEN
    """

    REQUIRED_CONSTANTS: tuple[str, ...] = ("V", "U", "F")
    REQUIRED_FUNCTORS: tuple[str, ...] = ("E", "B_V", "S_int")

    def __init__(self, dictionary: SymbolDictionary, session_id: str = "SESSION-001") -> None:
        """Inicjalizuje orkiestrator po weryfikacji minimalnego alfabetu bazowego."""
        self.dictionary: SymbolDictionary = dictionary
        self.session_id: str = session_id
        self._trace_log: List[str] = []
        self._last_status: str = "INITIALIZED"
        self._verify_minimum_alphabet()

    def _verify_minimum_alphabet(self) -> None:
        """Sprawdza, czy słownik zawiera wymagane stałe trynarne i funktory pierwotne."""
        for const_tok in self.REQUIRED_CONSTANTS:
            if not self.dictionary.contains(const_tok):
                raise LmtrivError(
                    f"Brak wymaganej stałej trynarnej '{const_tok}' w słowniku.",
                    token=const_tok,
                )
        for func_tok in self.REQUIRED_FUNCTORS:
            if not self.dictionary.contains(func_tok):
                raise LmtrivError(
                    f"Brak wymaganego funktora pierwotnego '{func_tok}' w słowniku.",
                    token=func_tok,
                )
        self.record_step("Zweryfikowano minimalny alfabet bazowy (V, U, F, E, B_V, S_int).")

    def record_step(self, message: str) -> None:
        """Dopisuje pojedynczy, deterministyczny wpis do śladu wykonania sesji."""
        step_no: int = len(self._trace_log) + 1
        self._trace_log.append(f"[{step_no:04d}] {message}")
        self._last_status = message

    def get_trace(self) -> List[str]:
        """Zwraca kopię pełnego śladu kroków wykonanych w bieżącej sesji."""
        return list(self._trace_log)

    def snapshot(self) -> SessionSnapshot:
        """Tworzy niemutowalną migawkę bieżącego stanu słownika i sesji."""
        breakdown: Dict[str, int] = {
            role.value: len(self.dictionary.list_by_role(role)) for role in SymbolRole
        }
        return SessionSnapshot(
            session_id=self.session_id,
            total_symbols=self.dictionary.total_count(),
            role_breakdown=breakdown,
            executed_steps=len(self._trace_log),
            last_status=self._last_status,
        )

    def inspect_symbol(self, token: str) -> str:
        """Zwraca czytelny opis zarejestrowanego symbolu (lub rzuca UnknownSymbolError)."""
        entry = self.dictionary.get(token)
        cat_label: str = str(entry.category) if entry.category is not None else "structural"
        return f"{entry.token} [{entry.role.value}] :: {cat_label} — {entry.description}"


# End of orchestrator.py


