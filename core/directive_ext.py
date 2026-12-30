# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: directive_ext.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from core.ast_nodes import AppNode, AtomNode
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary, SymbolEntry
from core.exceptions import CategoryMismatchError
from core.notebook import ProofNotebook, ThesisEntry

class LesniewskiExtDirective:
    """Realizuje dyrektywe ekstensjonalnosci Lesniewskiego (Ext)."""

    def __init__(self, dictionary: SymbolDictionary, notebook: ProofNotebook) -> None:
        self.dictionary: SymbolDictionary = dictionary
        self.notebook: ProofNotebook = notebook

    def apply_ext(self, functor_left: str, functor_right: str) -> ThesisEntry:
        """Podnosi rownowaznosc na poziom dwoch funktorow o tej samej kategorii."""
        left_entry: SymbolEntry = self.dictionary.get(functor_left)
        right_entry: SymbolEntry = self.dictionary.get(functor_right)
        if left_entry.category is None or left_entry.category != right_entry.category:
            raise CategoryMismatchError("Ekstensjonalnosc wymaga zgodnych kategorii funktorow.")
        f_cat: AjdukiewiczCategory = left_entry.category
        ext_eq_cat: AjdukiewiczCategory = AjdukiewiczCategory.functor(
            AjdukiewiczCategory.sentence(),
            (f_cat, f_cat),
        )
        lhs: AtomNode = AtomNode(functor_left, f_cat, is_variable=False)
        rhs: AtomNode = AtomNode(functor_right, f_cat, is_variable=False)
        ext_thesis: AppNode = AppNode("E", ext_eq_cat, (lhs, rhs))
        return self.notebook.append_thesis(ext_thesis, rule="Ext")

# End of directive_ext.py
