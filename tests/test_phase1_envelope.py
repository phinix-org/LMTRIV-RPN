# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: tests/
# File: test_phase1_envelope.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Testy jednostkowe Fazy 1: otoczka techniczna, słownik, loader YAML, orkiestrator i CLI."""

import unittest
from pathlib import Path
from cli.lmtriv_rpn import LmtrivCliRunner
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary, SymbolRole
from core.exceptions import (
    CategoryMismatchError,
    LmtrivError,
    SymbolAlreadyExistsError,
    UnknownSymbolError,
)
from core.orchestrator import LmtrivOrchestrator
from sandbox.yaml_loader import YamlConfigLoader


class TestPhase1Envelope(unittest.TestCase):
    """Zestaw testów regresyjnych otoczki technicznej Fazy 1.

    Ownership: AGENT-GEN
    """

    ALPHABET_PATH: Path = Path("config/base_alphabet.yaml")

    def test_ajdukiewicz_categories_parsing_and_reduction(self) -> None:
        """Sprawdza parsowanie zapisu ułamkowego i poprawną redukcję kategorii."""
        cat_s: AjdukiewiczCategory = AjdukiewiczCategory.sentence()
        cat_n: AjdukiewiczCategory = AjdukiewiczCategory.name()
        cat_eq: AjdukiewiczCategory = AjdukiewiczCategory.from_notation("s/(s,s)")
        cat_eps: AjdukiewiczCategory = AjdukiewiczCategory.from_notation("s/(n,n)")
        self.assertEqual(cat_eq.apply((cat_s, cat_s)), cat_s)
        self.assertEqual(cat_eps.apply((cat_n, cat_n)), cat_s)
        with self.assertRaises(CategoryMismatchError):
            cat_eps.apply((cat_s, cat_n))

    def test_dictionary_rejects_unknown_and_duplicate_symbols(self) -> None:
        """Sprawdza blokadę niezadeklarowanych symboli oraz prób nadpisania wpisu."""
        dictionary: SymbolDictionary = SymbolDictionary()
        dictionary.register("V", SymbolRole.CONSTANT, AjdukiewiczCategory.sentence())
        with self.assertRaises(SymbolAlreadyExistsError):
            dictionary.register("V", SymbolRole.CONSTANT, AjdukiewiczCategory.sentence())
        with self.assertRaises(UnknownSymbolError):
            dictionary.get("UNDECLARED_VAR")

    def test_yaml_loader_populates_full_alphabet(self) -> None:
        """Weryfikuje poprawne wczytanie config/base_alphabet.yaml do SymbolDictionary."""
        dictionary: SymbolDictionary = SymbolDictionary()
        loader: YamlConfigLoader = YamlConfigLoader(self.ALPHABET_PATH)
        loader.load_into(dictionary)
        self.assertEqual(dictionary.total_count(), 27)
        self.assertEqual(str(dictionary.get("ε").category), "s/(n,n)")
        self.assertEqual(dictionary.get("DUP").role, SymbolRole.COMBINATOR)

    def test_orchestrator_validates_minimum_alphabet(self) -> None:
        """Sprawdza odrzucenie niekompletnego słownika przez LmtrivOrchestrator."""
        incomplete_dict: SymbolDictionary = SymbolDictionary()
        incomplete_dict.register("V", SymbolRole.CONSTANT, AjdukiewiczCategory.sentence())
        with self.assertRaises(LmtrivError):
            LmtrivOrchestrator(incomplete_dict)

    def test_cli_runner_snapshot_and_symbol_inspection(self) -> None:
        """Weryfikuje kody wyjścia LmtrivCliRunner dla poprawnych i błędnych flag."""
        runner_ok: LmtrivCliRunner = LmtrivCliRunner(["-c", str(self.ALPHABET_PATH)])
        self.assertEqual(runner_ok.run(), 0)
        runner_inspect: LmtrivCliRunner = LmtrivCliRunner(
            ["-c", str(self.ALPHABET_PATH), "-i", "S_int"]
        )
        self.assertEqual(runner_inspect.run(), 0)
        runner_fail: LmtrivCliRunner = LmtrivCliRunner(
            ["-c", str(self.ALPHABET_PATH), "-i", "MISSING_TOKEN"]
        )
        self.assertEqual(runner_fail.run(), 1)


# End of test_phase1_envelope.py




