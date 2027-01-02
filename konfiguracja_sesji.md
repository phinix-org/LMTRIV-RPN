---
position: 0520
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: konfiguracja_sesji.md
Version: 0.2.0
Created: 2027-01-02
Last Modified: 2027-01-02
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->


# Konfiguracja sesji tłumaczeniowej.

### KONFIGURACJA SESJI TŁUMACZENIOWEJ — `LMTRIV-RPN` (`v0.2.1`)

1. **Obowiązkowy punkt startowy (Context First):**
   Przed wygenerowaniem jakiegokolwiek pliku wczytaj i potwierdź znajomość:
   
   * `CODING_STANDARDS.md` (kodeks standardów, dyrektywy `[One-File-Per-Step:]`, `[Full-File-Only:]`, zakaz hardkodowania, obowiązkowe 8-liniowe nagłówki i stopki `# End of <filename>`),
   * `AI_CONTEXT.md` (`v1.1.0`), `API_INDEX.md` (`v0.1.0`) oraz `docs/ARCHITECTURAL_MANIFESTO.en.md` (`v0.1.0`).
   
2. **Numerowanie odpowiedzi:**
   Każdą odpowiedź rozpoczynaj od znacznika kroku w formacie **`[TRANS-STEP-001]`**, **`[TRANS-STEP-002]`** itd.
   
3. **Format wyjściowy (`Markdown Blocks`):**

   * Wszelki kod źródłowy, zaktualizowane pliki dokumentacji, raporty z tłumaczenia oraz podsumowania generuj wyłącznie wewnątrz **oznaczonych bloków Markdown** (` ```python `, ` ```yaml `, ` ```markdown `) wraz z pełnymi nagłówkami i stopkami umożliwiającymi automatyczną archiwizację.
   * Zachowaj rygor **`[One-File-Per-Step:]`** — dokładnie jeden przetłumaczony i wyczyszczony plik na odpowiedź.
   
4. **Zakres zadań w tej sesji:**

   * Przetłumaczenie wszystkich polskich komentarzy wewnętrznych, docstringów oraz komunikatów wyjątków w kodzie (`core/`, `sandbox/`, `cli/`, `tests/`) na precyzyjny techniczny język angielski (bez zmiany logiki ani nazw publicznych z `API_INDEX.md`).
   * Wdrożenie `SymbolDictionary.clone()` w `core/dictionary.py` oraz zastąpienie pętli kopiującej w `core/directive_def.py` wywołaniem `self.dictionary.clone()`.
