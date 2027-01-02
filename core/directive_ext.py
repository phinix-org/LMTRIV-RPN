# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: directive_ext.py
# Version: 0.2.0
# Created: 2026-12-30
# Last Modified: 2027-01-02
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Dyrektywa ekstensjonalności (Ext) z wymogiem udowodnionej tezy uniwersalnej."""

from core.ast_nodes import AppNode, AtomNode, ForallNode
from core.dictionary import SymbolDictionary
from core.exceptions import DirectiveViolationError
from core.notebook import ProofNotebook, ThesisEntry
from core.categories import AjdukiewiczCategory

class LesniewskiExtDirective:
    """Realizuje dyrektywę Ext na podstawie udowodnionej równoważności w Zeszycie."""

    def __init__(self, dictionary: SymbolDictionary, notebook: ProofNotebook) -> None:
        self.dictionary: SymbolDictionary = dictionary
        self.notebook: ProofNotebook = notebook

    def apply_ext(self, idx_equiv_thesis: int) -> ThesisEntry:
        """Weryfikuje tezę 'x f x g E @x Π' w Zeszycie i dopisuje 'f g E'."""
        premise = self.notebook.get(idx_equiv_thesis)
        if not isinstance(premise.ast, ForallNode):
            raise DirectiveViolationError("Ext wymaga tezy ogólnej 'x f x g E @x Π'.")
        bound_var = premise.ast.bound_var
        body = premise.ast.body
        if not isinstance(body, AppNode) or body.functor_token != "E" or len(body.args) != 2:
            raise DirectiveViolationError("Ciałem tezy dla Ext musi być równoważność 'E'.")
        left_app, right_app = body.args
        if not isinstance(left_app, AppNode) or not isinstance(right_app, AppNode):
            raise DirectiveViolationError("Ext wymaga aplikacji dwóch funktorów do zmiennej.")
        if len(left_app.args) != 1 or len(right_app.args) != 1:
            raise DirectiveViolationError("Ext w v0.2.0 obsługuje funktory jednoargumentowe.")
        if not isinstance(left_app.args[0], AtomNode) or left_app.args[0].token != bound_var:
            raise DirectiveViolationError("Lewy argument funktora musi być zmienną wiązaną.")
        if not isinstance(right_app.args[0], AtomNode) or right_app.args[0].token != bound_var:
            raise DirectiveViolationError("Prawy argument funktora musi być zmienną wiązaną.")
        f_left, f_right = left_app.functor_token, right_app.functor_token
        entry_left = self.dictionary.get(f_left)
        entry_right = self.dictionary.get(f_right)
        f_cat: AjdukiewiczCategory = entry_left.category
        ext_eq_cat: AjdukiewiczCategory = AjdukiewiczCategory.functor(
            AjdukiewiczCategory.sentence(), (f_cat, f_cat)
        )
        lhs = AtomNode(token=f_left, node_category=f_cat, is_variable=False)
        rhs = AtomNode(token=f_right, node_category=f_cat, is_variable=False)
        ext_ast = AppNode(functor_token="E", functor_category=ext_eq_cat, args=(lhs, rhs))
        return self.notebook.append_thesis(ext_ast, rule="Ext", premises=(idx_equiv_thesis,))

# End of directive_ext.py
