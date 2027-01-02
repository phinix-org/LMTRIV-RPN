---
position: 0530
hide_from_menu: false
---

# To Do: Założenia projektowe dla SymbolDictionary.clone() 
#### 1. Założenia projektowe dla SymbolDictionary.clone() 

Metoda `clone(self) -> "SymbolDictionary"` w klasie `SymbolDictionary` (`core/dictionary.py`) rozwiązuje problem bezpośredniego odwołania `self.dictionary._entries.values()` w `core/directive_def.py`, zachowując pełną hermetyzację obiektową i niemutowalność wpisów:

1. **Cel i czysta hermetyzacja:**
   * Klasa zewnętrzna (`LesniewskiDefDirective`) nie powinna sięgać do prywatnego słownika `_entries` wewnątrz `SymbolDictionary`. Zamiast tego wywołuje jednoznaczną metodę publiczną `local_ctx = self.dictionary.clone()`.
2. **Bezpieczeństwo kopii (`Shallow Copy` na niemutowalnych obiektach):**
   * Każdy wpis `SymbolEntry` jest zamrożoną strukturą `@dataclass(frozen=True)`, a jego pole `definition` jest niemutowalną krotką `Tuple[str, ...]`.
   * Dzięki temu utworzenie nowej instancji `SymbolDictionary` i skopiowanie do niej referencji wpisów (`cloned._entries = dict(self._entries)`) jest w 100% bezpieczne (modyfikacja klonu nie może naruszyć oryginału) i działa w czasie liniowym O(N) bez zbędnego narzutu pamięciowego `copy.deepcopy`.
3. **Niezależność rejestru`append-only`:**
   * Dodanie tymczasowych zmiennych lokalnych (`_def_arg_0`, `_def_arg_1`) do `local_ctx` modyfikuje wyłącznie słownik `cloned._entries`, pozostawiając główny rejestr `self.dictionary` całkowicie nietknięty.
4. **Implementacja w`core/dictionary.py` (3 linie):**

python
         
         def clone(self) -> "SymbolDictionary":
             """Tworzy niezależną, płytką kopię słownika z niemutowalnymi wpisami SymbolEntry."""
             cloned: SymbolDictionary = SymbolDictionary()
             cloned._entries = dict(self._entries)
             return cloned
         

Używaj kodu z rozwagą.

_(Natomiast w`core/directive_def.py` całą pętlę kopiującą zastępujesz jedną linijką: `local_ctx: SymbolDictionary = self.dictionary.clone()`)._
