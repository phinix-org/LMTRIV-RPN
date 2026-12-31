# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: cli/
# File: lmtriv_rpn.py
# Version: 0.3.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Jedyny punkt wejścia CLI (lmtriv-rpn / lmtriv) spajający loader YAML i orkiestrator."""

import argparse
import sys
from pathlib import Path
from typing import List, Optional
from core.dictionary import SymbolDictionary
from core.exceptions import LmtrivError
from core.orchestrator import LmtrivOrchestrator, SessionSnapshot
from sandbox.yaml_loader import YamlConfigLoader
from sandbox.benchmark_runner import LmtrivBenchmarkRunner
from sandbox.axiom_loader import YamlAxiomLoader
from core.notebook import ProofNotebook

class LmtrivCliRunner:
    """Hermetyczna klasa uruchamiająca sesję LMTRIV-RPN z poziomu terminala.

    Ownership: AGENT-GEN
    """

    DEFAULT_ALPHABET_PATH: Path = Path("config/base_alphabet.yaml")

    def __init__(self, argv: Optional[List[str]] = None) -> None:
        """Inicjalizuje parser argumentów wiersza poleceń."""
        self.argv: List[str] = argv if argv is not None else sys.argv[1:]

    def run(self) -> int:
        """Wykonuje polecenie CLI i zwraca standardowy kod wyjścia (0 = sukces, 1 = błąd)."""
        parser: argparse.ArgumentParser = self._build_parser()
        args: argparse.Namespace = parser.parse_args(self.argv)
        try:
            alphabet_file: Path = Path(args.config)
            dictionary: SymbolDictionary = SymbolDictionary()
            loader: YamlConfigLoader = YamlConfigLoader(alphabet_file)
            loader.load_into(dictionary)
            orchestrator: LmtrivOrchestrator = LmtrivOrchestrator(
                dictionary=dictionary,
                session_id=args.session,
            )
            if args.benchmark:
                for line in LmtrivBenchmarkRunner(dictionary).run_all():
                    print(line)
                return 0
            if args.prove:
                notebook = ProofNotebook()
                loaded = YamlAxiomLoader(Path(args.prove)).load_into(dictionary, notebook)
                print(f"=== LMTRIV-RPN PROVE: {args.prove} (wpisy: {loaded}) ===")
                for entry in notebook.all_entries():
                    print(f"  [{entry.index:03d}] ({entry.rule}) {' '.join(entry.ast.to_rpn())}")
                return 0
            if args.inspect:
                print(orchestrator.inspect_symbol(args.inspect))
                return 0
            self._print_snapshot(orchestrator.snapshot(), orchestrator.get_trace())
            return 0
        except LmtrivError as exc:
            print(f"[LMTRIV-ERROR] {exc}", file=sys.stderr)
            return 1
    def _build_parser(self) -> argparse.ArgumentParser:
        """Buduje deterministyczny parser flag wiersza poleceń."""
        parser: argparse.ArgumentParser = argparse.ArgumentParser(
            prog="lmtriv-rpn",
            description="LMTRIV-RPN — Reistyczny Inskrypcyjny Silnik Dowodowy (V, U, F)",
        )
        parser.add_argument(
            "-c",
            "--config",
            default=str(self.DEFAULT_ALPHABET_PATH),
            help="Ścieżka do pliku alfabetu YAML (domyślnie: config/base_alphabet.yaml)",
        )
        parser.add_argument(
            "-s",
            "--session",
            default="SESSION-001",
            help="Identyfikator sesji dowodowej (domyślnie: SESSION-001)",
        )
        parser.add_argument(
            "-i",
            "--inspect",
            default="",
            help="Wyświetla definicję i kategorię Ajdukiewicza wskazanego symbolu ze słownika",
        )
        parser.add_argument(
            "-b", 
            "--benchmark", 
            action="store_true", 
            help="Uruchamia benchmarki",
        )
        parser.add_argument("-p", "--prove", metavar="YAML_PATH", help="Wykonuje scenariusz dowodowy YAML.")
        return parser

    @staticmethod
    def _print_snapshot(snap: SessionSnapshot, trace: List[str]) -> None:
        """Wypisuje czytelną migawkę stanu sesji oraz dziennik wykonanych kroków."""
        print(f"=== LMTRIV-RPN [{snap.session_id}] ===")
        print(f"Zarejestrowane symbole: {snap.total_symbols} | Rozkład ról: {snap.role_breakdown}")
        print(f"Status: {snap.last_status}")
        for line in trace:
            print(f"  {line}")

    @classmethod
    def entrypoint(cls) -> None:
        """Statyczny punkt wejścia wywoływany przez skrypty konsolowe lmtriv-rpn oraz lmtriv."""
        sys.exit(cls().run())


if __name__ == "__main__":
    LmtrivCliRunner.entrypoint()

# End of lmtriv_rpn.py



