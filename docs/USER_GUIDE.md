---
position: 0010
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: USER_GUIDE.pl.md
Version: 0.1.0
Created: 2026-12-31
Last Modified: 2026-12-31
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# Instrukcja Obsługi — `LMTRIV-RPN`

**`LMTRIV-RPN`** to inskrypcyjny weryfikator dowodów oparty na systemach Stanisława Leśniewskiego (Prototetyka Trynarna, Ontologia, Mereologia), rachunku kategorii Ajdukiewicza oraz zapisie beznawiasowym RPN.

---

## 1. Uruchamianie z Wiersza Poleceń (`CLI`)

Po instalacji pakietu ([local installation HowTo](01_pyproject.md)) dostępne są polecenia `lmtriv` oraz `lmtriv-rpn`:

* `lmtriv` — wczytuje domyślny alfabet (`config/base_alphabet.yaml`) i wyświetla migawkę stanu sesji.
* `lmtriv -i S_int` — wyświetla kategorię składniową, rolę i opis wskazanego symbolu ze słownika.
* `lmtriv -b` — uruchamia automatyczne benchmarki: dowód w Prototetyce oraz audyt 16 bramek kropkowych `[2 × 2]`.
* `lmtriv -p config/axioms_protothetic.yaml` — wykonuje scenariusz dowodowy z pliku YAML i wypisuje Zeszyt Tez.
* `lmtriv -c sciezka/alfabet.yaml -p sciezka/dowod.yaml` — uruchamia dowód na własnym pliku alfabetu.

---

## 2. Pisanie Scenariuszy Dowodowych w YAML

Plik scenariusza składa się z trzech opcjonalnych sekcji przetwarzanych sekwencyjnie przez [YamlAxiomLoader](18_axiom_loader.md):

```yaml
axioms:
  - id: "A1"
    tokens: "p p E @p Π"
    description: "Aksjomat tożsamości"

definitions:
  - id: "D1"
    symbol: "N"
    category: "s/s"
    tokens: "F E"
    description: "Negacja symetryczna"

steps:
  - rule: "Sub"
    thesis: "0"
    var: "p"
    tokens: "V"
```

### Obsługiwane kroki w sekcji `steps:`
* **`Sub` (Podstawianie):** parametry `thesis` (indeks tezy), `var` (zmienna), `tokens` (wyrażenie RPN).
* **`Det` (Odrywanie):** parametry `premise` (indeks przesłanki `A`), `equiv` (indeks równoważności `A B E`).
* **`Dis` (Rozdzielanie):** parametr `equiv` (indeks tezy `(A B E) @x Π`).
* **`Ext` (Ekstensjonalność):** parametry `left` oraz `right` (symbole dwóch funktorów o tej samej kategorii).

---

## 3. Weryfikacja Negatywna i Higiena Składni

System pracuje w trybie **Fail-Fast**: każde użycie niezadeklarowanego symbolu, niezgodność kategorii Ajdukiewicza lub niedomiar stosu natychmiast odrzuca formułę komunikatem `[LMTRIV-ERROR]` i kodem wyjścia `1`, chroniąc [ProofNotebook](11_notebook.md) przed wpisaniem błędnej tezy.

<!-- End of USER_GUIDE.pl.md -->
