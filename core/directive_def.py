# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: directive_def.py
# Version: 0.2.0
# Created: 2026-12-30
# Last Modified: 2027-01-02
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
        cat: AjdukiewiczCategory = AjdukiewiczCategory.from_notation(cat_notation)
        local_ctx: SymbolDictionary = SymbolDictionary()
        for existing in self.dictionary._entries.values():
            local_ctx.register(existing.token, existing.role, existing.category, existing.definition, existing.description)
        arg_tokens: List[str] = self._prepare_temp_args(cat, local_ctx)
        parser: RpnParser = RpnParser(local_ctx)
        rhs_ast: InscriptionalNode = parser.parse(arg_tokens + body_tokens)
        local_ctx.register(new_symbol, SymbolRole.DEFINED_FUNCTOR, cat, tuple(body_tokens))
        self.dictionary.register(new_symbol, SymbolRole.DEFINED_FUNCTOR, cat, tuple(body_tokens))
        lhs_ast: InscriptionalNode = parser.parse(arg_tokens + [new_symbol])
        eq_cat: AjdukiewiczCategory = AjdukiewiczCategory.from_notation("s/(s,s)")
        def_thesis: AppNode = AppNode("E", eq_cat, (lhs_ast, rhs_ast))
        return self.notebook.append_thesis(def_thesis, rule="Def")

    def _prepare_temp_args(self, cat: AjdukiewiczCategory, target_dict: SymbolDictionary) -> List[str]:
        tokens: List[str] = []
        for idx, arg_cat in enumerate(cat.args):
            tok: str = f"_def_arg_{idx}"
            target_dict.register(tok, SymbolRole.VARIABLE, arg_cat)
            tokens.append(tok)
        return tokens

# End of directive_def.py
