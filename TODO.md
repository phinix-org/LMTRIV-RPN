---
position: 0170
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: /
File: TODO.md
Version: 0.1.0
Created: 2027-01-01
Last Modified: 2027-01-01
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# TODO.md — Mapa Rozwoju i Audytu `LMTRIV-RPN`

Zestawienie zaplanowanych prac po osiągnięciu kamienia milowego **`v0.2.0`** (`16/16` testów `OK`, pełny zarys Prototetyki, Ontologii, Mereologii oraz CLI `lmtriv -p`).

---

## Faza A — Audyt Niezależny, Tłumaczenie i Publikacja (Priorytet 1 — Nowa Sesja)

1. **Krzyżowa weryfikacja `API_INDEX.md` z kodem źródłowym:**
   * Przegląd wszystkich 18 modułów (`core/`, `sandbox/`, `cli/`, `tests/`) pod kątem zgodności nazw klas, metod, typów i zmiennych ze słownikiem `API_INDEX.md`.
2. **Tłumaczenie komentarzy, docstringów i komunikatów na język angielski:**
   * Przełożenie wszystkich polskich komentarzy wewnątrz kodu i komunikatów błędów na precyzyjny techniczny język angielski (przy zachowaniu polskich nagłówków/dokumentacji `.pl.md`), połączone z przeglądem linia po linii.
3. **Domknięcie dokumentacji teoretycznej i archiwizacji Zenodo:**
   * Dołączenie zwięzłego wprowadzenia teoretycznego (reizm, kategorie Ajdukiewicza, zapis kropkowy `[2 × 2]`, logika falowa `V, U, F`) do repozytoriów GitLab i GitHub.
   * Przygotowanie metadanych `CITATION.cff` oraz `.zenodo.json` pod publikację w kolekcji [The Scottish Club / Klub Szkocki](https://zenodo.org "Zenodo Scottish Club").

---

## Faza B — Utwardzenie Weryfikacji Negatywnej i Otwarte Drzewo Dowodowe (`v0.3.0`)

1. **Strukturalna Weryfikacja Negatywna (Zero Raw Tracebacks):**
   * Przechwycenie wszystkich błędów składni YAML, brakujących kluczy (`KeyError`), błędnych indeksów (`ValueError`) i naruszeń reguł na poziomie `YamlAxiomLoader` oraz `LmtrivCliRunner` — zwracanie czystego raportu negatywnej weryfikacji (`[LMTRIV-REJECTED]`) z kodem wyjścia `1` bez zrzutów stosu Pythona.
2. **Egzekwowanie Otwartego Drzewa Zweryfikowanych Tez (DAG Audyt):**
   * Rozbudowa `ThesisEntry` i `ProofNotebook` o jawne śledzenie grafu zależności (DAG) oraz opcję zablokowania dopisywania dowolnych nowych aksjomatów po zainicjowaniu sesji (`strict_deductive_mode`), tak aby każde kolejne twierdzenie musiało wynikać wyłącznie z wcześniej udowodnionych tez i zarejestrowanych definicji.

---

## Faza C — Interaktywny Debugger `SST-RPN` (*Screen Scroll Tracer*) (`v0.3.5`)

1. **Wzorzec klasycznego debuggera DOS-owego `SST` (*Screen Scroll Tracer*):**
   * Implementacja modułu `sandbox/sst_tracer.py` (`lmtriv --trace <scenariusz.yaml>`) działającego w trybie krokowym (`Step-Into` token po tokenie RPN oraz `Step-Over` krok po kroku dyrektywy `Sub`/`Det`/`Dis`/`Def`/`Ext`).
   * Przewijany ekran inspekcji podzielony na 4 strefy:
     1. **Taśma instrukcji RPN / kroków dowodu** (z podświetleniem bieżącego tokenu),
     2. **Rejestr Stosu na żywo** (aktualna zawartość `stack` wraz z kategoriami Ajdukiewicza każdego elementu),
     3. **Podgląd Zeszytu Tez (`ProofNotebook`)** i aktywnych zmiennych podstawienia,
     4. **Podgląd Słownika (`SymbolDictionary`)** dla aktualnie przetwarzanego symbolu.

---

## Faza D — Lekkie API Sieciowe i Wizualizacje (`v0.4.0`)

1. **Bez-zależnościowy serwer HTTP/JSON (`sandbox/api_server.py`):**
   * Oparty wyłącznie na bibliotece standardowej Pythona (`http.server` + `json`), udostępniający punkty końcowe `/inspect`, `/parse`, `/prove` oraz `/gates2x2` dla interaktywnych wizualizacji w dokumentacji MkDocs i zewnętrznych narzędzi badawczych.

<!-- End of TODO.md -->
