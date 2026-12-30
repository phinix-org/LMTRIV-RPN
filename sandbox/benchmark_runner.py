# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: /sandbox/
# File: benchmark_runner.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import List
from core.dictionary import SymbolDictionary
from core.directive_def import LesniewskiDefDirective
from core.directives_core import LesniewskiCoreDirectives
from core.gates_2x2 import LesniewskiGateBank2x2
from core.notebook import ProofNotebook
from core.oracle_l3 import TernaryOracleL3

class LmtrivBenchmarkRunner:
    """Uruchamia automatyczne benchmarki dowodowe i sprzetowe LMTRIV-RPN."""

    def __init__(self, dictionary: SymbolDictionary) -> None:
        self.dictionary: SymbolDictionary = dictionary

    def run_all(self) -> List[str]:
        """Wykonuje Benchmark 1 (Prototetyka) oraz Benchmark 2 (16 bramek 2x2)."""
        report: List[str] = ["--- BENCHMARK 1: Jadro Syntaktyczne (Prototetyka) ---"]
        notebook: ProofNotebook = ProofNotebook()
        core: LesniewskiCoreDirectives = LesniewskiCoreDirectives(self.dictionary, notebook)
        t0 = core.assert_axiom(["V"])
        t1 = core.assert_axiom(["p", "p", "E", "@p", "Π"])
        t2 = core.rule_sub(t1.index, "p", ["V"])
        t3 = core.rule_det(t0.index, t2.index)
        LesniewskiDefDirective(self.dictionary, notebook).apply_def("N", ["F", "E"], "s/s")
        report.append(f"Zeszyt tez: {notebook.count()} wpisow | Ostatnia teza Det: {t3.ast.to_rpn()}")

        report.append("--- BENCHMARK 2: 16 Bramek [2x2] i Interferencja S_int ---")
        gate_count: int = len(LesniewskiGateBank2x2.GATES)
        u_wave: str = TernaryOracleL3.eval_binary("S_int", "V", "F")
        imp_uu: str = TernaryOracleL3.eval_binary("C_imp", "U", "U")
        report.append(f"Bramki [2x2]: {gate_count}/16 | S_int(V,F)={u_wave} | C_imp(U,U)={imp_uu}")
        return report


# End of benchmark_runner.py
