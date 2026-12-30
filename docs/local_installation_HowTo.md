---
position: 0100
hide_from_menu: false
---
# local installation HowTo
### Jak to zainstalować i przetestować lokalnie w trybie edytowalnym (pip install -e .)?
Po zapisaniu plików w katalogu repozytorium (pamiętając o pustych plikach znacznikowych core/__init__.py, cli/__init__.py i sandbox/__init__.py):

1. Uruchom w terminalu: pip install -e . --no-build-isolation
2. Od tego momentu w dowolnym katalogu działają oba polecenia:
  * lmtriv (lub lmtriv-rpn) — wczytuje config/base_alphabet.yaml, weryfikuje alfabet V, U, F, E, B_V, S_int i drukuje SessionSnapshot,
  * lmtriv -i E — wyświetla definicję i kategorię Ajdukiewicza (s/(s,s)) funktora E.
