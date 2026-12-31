# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: sandbox/
# File: axiom_loader.py
# Version: 0.2.0
# Created: 2026-12-31
# Last Modified: 2026-12-31
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Zewnetrzny loader scenariuszy YAML (aksjomaty, definicje i kroki dowodowe)."""

from pathlib import Path
from typing import Dict, List, Tuple
from core.dictionary import SymbolDictionary
from core.directive_def import LesniewskiDefDirective
from core.directive_ext import LesniewskiExtDirective
from core.directives_core import LesniewskiCoreDirectives
from core.exceptions import LmtrivError
from core.notebook import ProofNotebook


class YamlAxiomLoader:
    """Wczytuje aksjomaty, definicje i kroki dowodowe z pliku YAML do Zeszytu Tez."""

    def __init__(self, yaml_path: Path) -> None:
        self.yaml_path: Path = yaml_path

    def load_into(self, dictionary: SymbolDictionary, notebook: ProofNotebook) -> int:
        """Wykonuje caly scenariusz YAML i zwraca liczbe dopisanych wpisow."""
        if not self.yaml_path.exists():
            raise LmtrivError(f"Brak pliku scenariusza YAML: '{self.yaml_path}'.")
        core = LesniewskiCoreDirectives(dictionary, notebook)
        def_dir = LesniewskiDefDirective(dictionary, notebook)
        ext_dir = LesniewskiExtDirective(dictionary, notebook)
        count: int = 0
        for kind, entry in self._parse_items(self.yaml_path.read_text(encoding="utf-8").splitlines()):
            if kind == "axioms":
                core.assert_axiom(entry["tokens"].split())
            elif kind == "definitions":
                def_dir.apply_def(entry["symbol"], entry["tokens"].split(), entry["category"])
            elif kind == "steps":
                self._execute_step(entry, core, ext_dir)
            count += 1
        return count

    @staticmethod
    def _execute_step(
        entry: Dict[str, str],
        core: LesniewskiCoreDirectives,
        ext_dir: LesniewskiExtDirective,
    ) -> None:
        """Wykonuje pojedynczy krok dowodowy (Det, Sub, Dis lub Ext)."""
        rule: str = entry["rule"]
        if rule == "Sub":
            core.rule_sub(int(entry["thesis"]), entry["var"], entry["tokens"].split())
        elif rule == "Det":
            core.rule_det(int(entry["premise"]), int(entry["equiv"]))
        elif rule == "Dis":
            core.rule_dis(int(entry["equiv"]))
        elif rule == "Ext":
            ext_dir.apply_ext(entry["left"], entry["right"])
        else:
            raise LmtrivError(f"Nieznana regula w sekcji steps: '{rule}'.")

    @staticmethod
    def _parse_items(lines: List[str]) -> List[Tuple[str, Dict[str, str]]]:
        """Deterministyczny parser sekcji axioms, definitions oraz steps."""
        items: List[Tuple[str, Dict[str, str]]] = []
        sec: str = ""
        cur: Dict[str, str] = {}
        for raw in lines:
            s: str = raw.strip()
            if not s or s.startswith("#"):
                continue
            if s in ("axioms:", "definitions:", "steps:"):
                if sec and cur:
                    items.append((sec, cur))
                sec, cur = s[:-1], {}
            elif s.startswith("- "):
                if sec and cur:
                    items.append((sec, cur))
                cur = {}
                k, _, v = s[2:].partition(":")
                cur[k.strip()] = v.strip().strip('"')
            elif ":" in s and sec:
                k, _, v = s.partition(":")
                cur[k.strip()] = v.strip().strip('"')
        if sec and cur:
            items.append((sec, cur))
        return items

# End of axiom_loader.py
