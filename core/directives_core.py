# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: core/
# File: directives_core.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

from typing import List
from core.ast_nodes import AppNode, ForallNode, InscriptionalNode
from core.dictionary import SymbolDictionary
from core.exceptions import DirectiveViolationError
from core.notebook import ProofNotebook, ThesisEntry
from core.parser import RpnParser

class LesniewskiCoreDirectives:
    """Silnik dyrektyw dedukcyjnych Lesniewskiego: Det, Sub oraz Dis."""

    def __init__(self, dictionary: SymbolDictionary, notebook: ProofNotebook) -> None:
        self.dictionary: SymbolDictionary = dictionary
        self.notebook: ProofNotebook = notebook
        self.parser: RpnParser = RpnParser(dictionary)

    def assert_axiom(self, tokens: List[str]) -> ThesisEntry:
        """Parsuje aksjomat RPN i dopisuje go do Zeszytu."""
        ast: InscriptionalNode = self.parser.parse(tokens)
        return self.notebook.append_thesis(ast, rule="AXIOM")

    def rule_det(self, idx_premise: int, idx_equiv: int) -> ThesisEntry:
        """Dyrektywa Odrywania (Det): z A oraz (A B E) wyprowadza B."""
        premise: ThesisEntry = self.notebook.get(idx_premise)
        equiv: ThesisEntry = self.notebook.get(idx_equiv)
        if not isinstance(equiv.ast, AppNode) or equiv.ast.functor_token != "E":
            raise DirectiveViolationError("Druga przeslanka Det musi byc rownowaznoscia E.")
        left_node, right_node = equiv.ast.args
        if left_node != premise.ast:
            raise DirectiveViolationError("Lewa strona rownowaznosci nie pasuje do przeslanki.")
        return self.notebook.append_thesis(right_node, rule="Det", premises=(idx_premise, idx_equiv))

    def rule_sub(self, idx_thesis: int, var_name: str, replacement_tokens: List[str]) -> ThesisEntry:
        """Dyrektywa Podstawiania (Sub): podstawia wyrazenie za zmienna wolna lub zwiazana."""
        thesis: ThesisEntry = self.notebook.get(idx_thesis)
        replacement: InscriptionalNode = self.parser.parse(replacement_tokens)
        target: InscriptionalNode = thesis.ast
        if isinstance(target, ForallNode) and target.bound_var == var_name:
            target = target.body
        elif var_name not in target.free_vars():
            raise DirectiveViolationError(f"Zmienna '{var_name}' nie wystepuje w tezie.")
        substituted: InscriptionalNode = target.substitute(var_name, replacement)
        return self.notebook.append_thesis(substituted, rule="Sub", premises=(idx_thesis,))

    def rule_dis(self, idx_equiv: int) -> ThesisEntry:
        """Dyrektywa Rozdzielania (Dis): rozdziela kwantyfikator nad rownowaznoscia E."""
        thesis: ThesisEntry = self.notebook.get(idx_equiv)
        if not isinstance(thesis.ast, ForallNode):
            raise DirectiveViolationError("Dis wymaga tezy zaczynajacej sie od kwantyfikatora.")
        body: InscriptionalNode = thesis.ast.body
        if not isinstance(body, AppNode) or body.functor_token != "E":
            raise DirectiveViolationError("Cialo kwantyfikatora w Dis musi byc rownowaznoscia E.")
        var_name: str = thesis.ast.bound_var
        left_q: ForallNode = ForallNode(bound_var=var_name, body=body.args[0])
        right_q: ForallNode = ForallNode(bound_var=var_name, body=body.args[1])
        distributed: AppNode = AppNode("E", body.functor_category, (left_q, right_q))
        return self.notebook.append_thesis(distributed, rule="Dis", premises=(idx_equiv,))

# End of directives_core.py
