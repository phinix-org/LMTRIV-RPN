# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: directive_def.py
# Version: 0.1.2
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import List
from core.ast_nodes import AppNode, InscriptionalNode
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary, SymbolRole
from core.notebook import ProofNotebook, ThesisEntry
from core.parser import RpnParser

class LesniewskiDefDirective:
    """Realizuje dyrektywe definicyjna Lesniewskiego (Def)."""

    def __init__(self, dictionary: SymbolDictionary, notebook: ProofNotebook) -> None:
        self.dictionary: SymbolDictionary = dictionary
        self.notebook: ProofNotebook = notebook

    def apply_def(self, new_symbol: str, body_tokens: List[str], cat_notation: str) -> ThesisEntry:
        """Rejestruje nowy funktor i dopisuje teze definicyjna do Zeszytu."""
        cat: AjdukiewiczCategory = AjdukiewiczCategory.from_notation(cat_notation)
        arg_tokens: List[str] = self._prepare_temp_args(cat)
        parser: RpnParser = RpnParser(self.dictionary)
        rhs_ast: InscriptionalNode = parser.parse(arg_tokens + body_tokens)
        self.dictionary.register(
            token=new_symbol,
            role=SymbolRole.DEFINED_FUNCTOR,
            category=cat,
            definition=tuple(body_tokens),
        )
        lhs_ast: InscriptionalNode = parser.parse(arg_tokens + [new_symbol])
        eq_cat: AjdukiewiczCategory = AjdukiewiczCategory.from_notation("s/(s,s)")
        def_thesis: AppNode = AppNode("E", eq_cat, (lhs_ast, rhs_ast))
        return self.notebook.append_thesis(def_thesis, rule="Def")

    def _prepare_temp_args(self, cat: AjdukiewiczCategory) -> List[str]:
        """Rejestruje tymczasowe argumenty dla ciala definicji funktorowej."""
        tokens: List[str] = []
        base_id: int = self.dictionary.total_count()
        for idx, arg_cat in enumerate(cat.args):
            tok: str = f"_def_arg_{base_id}_{idx}"
            self.dictionary.register(tok, SymbolRole.VARIABLE, arg_cat)
            tokens.append(tok)
        return tokens

# End of directive_def.py
