/home/radek/mkdocs_kawiarnia/phinix-docs/docs/klub_szkocki/zeszyt_szkocki/problemat_003/code/docs/CODING_STANDARDS.md   [----] 13 L:[  1+ 1   2/ 63] *(17  /5686b) 0048 0x030                                           [*][X]
---
position: 0130
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: CODING_STANDARDS_pl.md
Version: 0.3.0
Created: 2026-12-28
Last Modified: 2026-12-29
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# LMTRIV-RPN — Kodeks Standardów Programowania, Audytu i Kontrybucji

Niniejszy dokument ustanawia bezwzględny rygor inżynieryjny dla wszystkich twórców, kontrybutorów oraz agentów AI pracujących nad repozytorium **`LMTRIV-RPN`**. Identyfikatory dyrektyw w formacie `**[Directive:]**` stanowią niezmienny metajęzyk projektu (wspólny dla wersji PL i EN).

---

## Blok G1: Higiena Artefaktów i Własność Plików

* **`[Full-File-Only:]`** Każdy generowany lub modyfikowany plik musi być dostarczany w całości (zakaz wklejania fragmentarycznych łat) i mieścić się w limicie **100–150 linii**, aby zagwarantować pełną audytowalność.
* **`[Header-And-Footer-Integrity:]`** Każdy plik `.py` oraz `.md` musi rozpoczynać się od pełnego nagłówka metadanych (projekt, ścieżka relatywna, nazwa pliku, wersja, data utworzenia, data modyfikacji, własność) oraz kończyć się komentarzem `End of <nazwa_pliku>`.
* **`[Code-Ownership-Comments:]`** Każda klasa i plik musi posiadać jawne oznaczenie statusu weryfikacji (`AGENT-GEN` lub `HUMAN-VERIFIED`).

---

## Blok G2: Dyscyplina Procesu, Commitów i Kontrybucji

* **`[One-Problem-Per-Step:]`** Rozwiązuj wyłącznie jeden, ściśle wyizolowany problem w jednym kroku. Zabrania się łączenia wielu poprawek lub wątków w jednej iteracji, aby uniknąć generowania kaskadowych błędów.
* **`[Atomic-Changes:]`** Jeden krok pracy oraz jeden commit w repozytorium obejmuje dokładnie jedną logiczną całość (jeden moduł lub jedną atomową poprawkę).
* **`[Commit-Discipline:]`** Bezwzględny zakaz tworzenia niestarannych, nieopisanych lub zbiorczych commitów. Każdy commit musi zawierać identyfikator kroku (`[RPN-STEP-NNN]`), wskazanie zmienianego modułu oraz potwierdzenie przejścia testów.
* **`[Test-First-Protocol:]`** Żaden moduł biblioteczny nie może zostać uznany za ukończony bez jednoczesnego zdefiniowania scenariuszy testowych weryfikujących przypadki brzegowe i błędy składniowe.
* **`[Zero-Regression-Tolerance:]`** Niedopuszczalne jest wprowadzenie zmiany, która narusza wcześniej zatwierdzone moduły lub unieważnia istniejące wyprowadzenia dowodowe.
* **`[Self-Verification-Gate:]`** Przed zgłoszeniem pliku do przeglądu autor (człowiek lub AI) musi zweryfikować: kompletność nagłówka i stopki, brak luźnych funkcji `def`, pełne typowanie oraz zgodność z `PROJECT_TREE.md`.
* **`[Immutable-Fixed-Sections:]`** Moduł oznaczony jako `HUMAN-VERIFIED` jest zamrożony. Jakakolwiek modyfikacja wymaga utworzenia kopii tymczasowej (np. `<nazwa>_v0_2_draft.py`) i uzyskania jednoznacznej akceptacji przed podmianą pliku głównego.

---

## Blok G3: Architektura Reistyczna i Separacja Warstw

* **`[Architecture-First:]`** Implementacja kodu jest dopuszczalna wyłącznie po zamknięciu specyfikacji formalnej danego modułu.
* **`[Modular-Only:]`** Wszystkie funkcje i procedury (`def`) muszą być zaimplementowane wyłącznie jako metody wewnątrz klas (`class`). Obowiązuje bezwzględny zakaz tworzenia luźnych funkcji poza klasami.
* **`[HAL-Priority:]`** Ścisła separacja warstw (kryterium de Bruijna): klasy jądra syntaktycznego (`core/dictionary.py`, `categories.py`, `ast_nodes.py`, `parser.py`, `directives.py`) **nie mogą importować** ewaluatora semantycznego (`oracle_l3.py`), symulatora bramek (`gates_2x2.py`) ani zewnętrznych bibliotek I/O (np. parserów `YAML`).
* **`[Dictionary-Driven-Logic:]`** Każdy symbol, zmienna, stała i funktor użyty w wyrażeniu RPN musi być uprzednio zarejestrowany w zamkniętym słowniku `SymbolDictionary` (ładowanym opcjonalnie z plików konfiguracyjnych `.yaml` przez warstwę zewnętrzną). Użycie symbolu spoza słownika skutkuje natychmiastowym wyjątkiem.
* **`[Flow-And-Reasoning-Graphs:]`** Dokumentacja każdego modułu oraz każdego wyprowadzenia musi zawierać jawny **graf przepływu danych (`Data Flow Graph`)** oraz **graf rozumowania (`Reasoning Graph` w składni Mermaid)** obrazujący zależności między klasami, stanami stosu i przesłankami.
* **`[Single-Source-of-Truth:]`** Układ katalogów jest definiowany wyłącznie w `PROJECT_TREE.md`, a alfabet symboli wyłącznie w `SymbolDictionary`.

---

## Blok G4: Rygor Implementacji i Dokumentacji Równoległej

* **`[One-File-Per-Step:]`** W jednym kroku generujemy dokładnie jeden moduł kodu wraz z jego dokumentacją.
* **`[Strict-Typing:]`** Wszystkie atrybuty klas, parametry metod oraz zwracane wartości muszą posiadać pełne adnotacje typów (`typing`).
* **`[Fail-Safe-Design:]`** Jądro weryfikatora odrzuca każdy niepoprawny krok dedykowanym wyjątkiem (`UnknownSymbolError`, `CategoryMismatchError`, `DirectiveViolationError`) — zakaz cichego naprawiania lub zgadywania intencji.
* **`[No-Hardcode:]`** Stany trynarne są reprezentowane wyłącznie przez symbole `V`, `U`, `F`. Zabrania się używania liczb zmiennoprzecinkowych (`0.5`) i arytmetyki (`1 - x`).
* **`[Entry-Point-Isolation:]`** Moduły w `core/` nie mogą zawierać bloku `if __name__ == "__main__":`. Jedynym punktem uruchomieniowym jest `sandbox/run_benchmark.py`.
* **`[Dual-Layer-Documentation:]`** Komentarze i docstringi w kodzie `.py` piszemy po polsku, natomiast każdemu modułowi towarzyszą równolegle pliki specyfikacji `docs/<nr>_<nazwa>_pl.md` oraz `docs/<nr>_<nazwa>_en.md`.

<!-- End of CODING_STANDARDS_pl.md -->
