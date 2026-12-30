# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: exceptions.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Moduł definiujący zamkniętą hierarchię wyjątków jądra weryfikatora LMTRIV-RPN."""


class LmtrivError(Exception):
    """Bazowa klasa wszystkich wyjątków podsystemu LMTRIV-RPN.

    Ownership: AGENT-GEN
    """

    def __init__(self, message: str, token: str = "") -> None:
        """Inicjalizuje wyjątek komunikatem diagnostycznym oraz opcjonalnym tokenem."""
        self.message: str = message
        self.token: str = token
        full_msg: str = f"{message} [token: '{token}']" if token else message
        super().__init__(full_msg)


class UnknownSymbolError(LmtrivError):
    """Wyjątek zgłaszany przy próbie użycia symbolu niezarejestrowanego w słowniku.

    Ownership: AGENT-GEN
    """


class SymbolAlreadyExistsError(LmtrivError):
    """Wyjątek zgłaszany przy próbie nadpisania istniejącego wpisu w słowniku.

    Ownership: AGENT-GEN
    """


class CategoryMismatchError(LmtrivError):
    """Wyjątek zgłaszany przy błędzie redukcji ułamków kategorii Ajdukiewicza.

    Ownership: AGENT-GEN
    """


class StackUnderflowError(LmtrivError):
    """Wyjątek zgłaszany przy niewystarczającej liczbie argumentów na stosie RPN.

    Ownership: AGENT-GEN
    """


class DirectiveViolationError(LmtrivError):
    """Wyjątek zgłaszany przy próbie dopisania tezy niezgodnej z 5 dyrektywami Leśniewskiego.

    Ownership: AGENT-GEN
    """


class SemanticLeakageError(LmtrivError):
    """Wyjątek zgłaszany przy wykryciu niedozwolonej arytmetyki lub stanu spoza {V, U, F}.

    Ownership: AGENT-GEN
    """


# End of exceptions.py
