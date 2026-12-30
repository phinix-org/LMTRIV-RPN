# Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
# Path: sandbox/
# File: yaml_loader.py
# Version: 0.1.0
# Created: 2026-12-30
# Last Modified: 2026-12-30
# Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)

"""Zewnętrzny moduł warstwy I/O ładujący konfigurację YAML do SymbolDictionary."""

from pathlib import Path
from typing import Dict, List, Optional
from core.categories import AjdukiewiczCategory
from core.dictionary import SymbolDictionary, SymbolRole
from core.exceptions import LmtrivError


class YamlConfigLoader:
    """Wczytuje plik alfabetu YAML i zasila instancję SymbolDictionary.

    Ownership: AGENT-GEN
    """

    SECTION_ROLES: Dict[str, SymbolRole] = {
        "constants": SymbolRole.CONSTANT,
        "primitive_functors": SymbolRole.PRIMITIVE_FUNCTOR,
        "combinators": SymbolRole.COMBINATOR,
        "quantifiers": SymbolRole.QUANTIFIER,
        "variables": SymbolRole.VARIABLE,
    }

    def __init__(self, config_path: Path) -> None:
        """Inicjalizuje loader ścieżką do pliku konfiguracyjnego YAML."""
        self.config_path: Path = config_path

    def load_into(self, dictionary: SymbolDictionary) -> SymbolDictionary:
        """Parsuje plik YAML i rejestruje wszystkie wpisy w przekazanym słowniku."""
        if not self.config_path.exists():
            raise LmtrivError(f"Brak pliku konfiguracyjnego YAML: '{self.config_path}'.")
        raw_lines: List[str] = self.config_path.read_text(encoding="utf-8").splitlines()
        parsed_sections: Dict[str, List[Dict[str, str]]] = self._parse_alphabet_yaml(raw_lines)
        for section_name, items in parsed_sections.items():
            role: SymbolRole = self.SECTION_ROLES[section_name]
            for item in items:
                self._register_item(dictionary, role, item)
        return dictionary

    def _register_item(
        self,
        dictionary: SymbolDictionary,
        role: SymbolRole,
        item: Dict[str, str],
    ) -> None:
        """Rejestruje pojedynczy wpis słownikowy po walidacji pola token i kategorii."""
        token: str = item.get("token", "").strip()
        if not token:
            raise LmtrivError("Wpis w pliku YAML nie zawiera wymaganego pola 'token'.")
        cat_raw: str = item.get("category", "").strip()
        category: Optional[AjdukiewiczCategory] = (
            AjdukiewiczCategory.from_notation(cat_raw) if cat_raw else None
        )
        description: str = item.get("description", "").strip()
        dictionary.register(
            token=token,
            role=role,
            category=category,
            description=description,
        )

    def _parse_alphabet_yaml(self, lines: List[str]) -> Dict[str, List[Dict[str, str]]]:
        """Deterministyczny parser sekcji alfabetu YAML bez zewnętrznych zależności."""
        sections: Dict[str, List[Dict[str, str]]] = {key: [] for key in self.SECTION_ROLES}
        current_section: str = ""
        current_item: Optional[Dict[str, str]] = None
        for raw_line in lines:
            stripped: str = raw_line.strip()
            if not stripped or stripped.startswith("#") or stripped == "alphabet:":
                continue
            if stripped.endswith(":") and not stripped.startswith("-"):
                section_key: str = stripped[:-1].strip()
                if section_key not in self.SECTION_ROLES:
                    raise LmtrivError(f"Nieznana sekcja w pliku YAML: '{section_key}'.")
                self._flush_item(sections, current_section, current_item)
                current_section = section_key
                current_item = None
            elif stripped.startswith("- "):
                self._flush_item(sections, current_section, current_item)
                current_item = {}
                self._assign_kv(current_item, stripped[2:].strip())
            elif current_item is not None and ":" in stripped:
                self._assign_kv(current_item, stripped)
        self._flush_item(sections, current_section, current_item)
        return sections

    @staticmethod
    def _flush_item(
        sections: Dict[str, List[Dict[str, str]]],
        section: str,
        item: Optional[Dict[str, str]],
    ) -> None:
        """Zapisuje ukończony rekord słownikowy do bieżącej sekcji."""
        if section and item is not None:
            sections[section].append(item)

    @staticmethod
    def _assign_kv(target: Dict[str, str], kv_line: str) -> None:
        """Wyodrębnia parę klucz: wartość i usuwa otaczające cudzysłowy."""
        key, sep, value = kv_line.partition(":")
        if sep != ":":
            raise LmtrivError(f"Błąd składni linii YAML: '{kv_line}'.")
        clean_val: str = value.strip().strip('"').strip("'")
        target[key.strip()] = clean_val


# End of yaml_loader.py

