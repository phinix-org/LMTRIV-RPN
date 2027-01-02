---
position: 0115
hide_from_menu: false
---

<!--
Project: LMTRIV-RPN (Leśniewski's Mereological Ternary Reistic Inscriptional Verifier in RPN)
Path: docs/
File: ARCHITECTURAL_MANIFESTO.pl.md
Version: 0.1.0
Created: 2027-01-01
Last Modified: 2027-01-01
Ownership: AGENT-GEN (Awaiting HUMAN-VERIFIED)
-->

# Manifest Architektoniczny i Filozoficzno-Fizyczny (`LMTRIV-RPN`)
Niniejszy dokument stanowi **kanoniczną wykładnię założeń projektowych** weryfikatora **`LMTRIV-RPN`**. Jego zadaniem jest precyzyjne rozgraniczenie pomiędzy:

1. **Świadomymi, celowymi innowacjami obliczeniowo-fizycznymi** względem historycznych prac Stanisława Leśniewskiego, Tadeusza Kotarbińskiego i Jana Łukasiewicza, a
2. **Niedoskonałościami implementacyjnymi („skrótami przez ZFC / algebrę Boole’a”)**, które podlegają bezwzględnej eliminacji w procesie audytu.

Dokument ten służy jako **obowiązujący punkt odniesienia dla wszystkich niezależnych audytorów (ludzkich oraz AI)** analizujących repozytorium `LMTRIV-RPN`.

---

## Graf Powiązań: Fundament Filozoficzny a Realizacja Obliczeniowa

```mermaid
flowchart TD
    PHIL["Szkoła Lwowsko-Warszawska<br/>(Leśniewski, Kotarbiński, Łukasiewicz, Ajdukiewicz)"] --> PROC["Reizm Procesualny<br/>(Materia = rezonanse i falki; relacja jest konkretem)"]
    PROC --> PHYS["Implementacja Sprzętowa<br/>(16 bramek kropkowych [2 × 2], metapowierzchnie AlGaN/GaN)"]
    PROC --> WAVE["Mereologiczne Falki Haara i Gabora<br/>(Czysta trynarność {V, U, F} bez arytmetyki R)"]
    PROC --> RPN["Odwrotna Notacja Polska (RPN)<br/>(Strumień inskrypcji + wielowarstwowy stos SWAP)"]
    PHYS --> KERNEL["Weryfikator LMTRIV-RPN<br/>(Otwarty system dedukcyjny + Zeszyt Tez)"]
    WAVE --> KERNEL
    RPN --> KERNEL
```

---

## 1. Od Reizmu Somatycznego do Reizmu Procesualnego

### 1.1. Korekta ontologii Kotarbińskiego w świetle fizyki rezonansowej
Klasyczny **reizm somatyczny** Tadeusza Kotarbińskiego zakładał, że istnieją wyłącznie statyczne bryły fizyczne (ciała), natomiast relacje, cechy czy zdarzenia są jedynie sposobami mówienia (onomatoidami). W interpretacji fizycznej przyjętej w **`LMTRIV-RPN`** ten podział ulega koniecznej korekcie na rzecz **reizmu procesualnego**:

* Na poziomie fundamentalnym materia jest układem **rezonansów i falek**.
* Oddziaływanie (relacja) nie jest zawieszoną w próżni abstrakcją platońską — **oddziaływanie jest konkretem fizycznym**, którego nie da się oddzielić od reistycznej „materii”.
* W pamięci maszyny obliczeniowej nadal odrzucamy platonistyczne hipostazy (zbiory puste, nieskończone uniwersa ZFC, hierachie typów `Type 0 : Type 1`). Jedynymi bytami w systemie są **konkretne fizyczne napisy (inskrypcje)** w Zeszycie Tez (`ProofNotebook`) oraz **konkretne stany rezonansowe** przepływające przez bramki logiczne.

### 1.2. Rozdzielenie: Definicja Bramki vs Stan Bramki
W pierwszym przybliżeniu **trynarność nie dotyczy samej definicji funktora (bramki logicznej) Leśniewskiego, lecz jej stanu**:

* **Funktory Leśniewskiego (`[2 × 2]`):** 16 dwuwejściowych bramek logicznych posiada bezpośrednią implementację fizyczną — m.in. w programowalnych metapowierzchniach terahercowych AlGaN/GaN HEMT (*Wang et al., Light: Science & Applications, 2026*, `doi.org/10.1038/s41377-026-02255-z`), gdzie sterowanie gęstością dwuwymiarowego gazu elektronowego (2DEG) rekonfiguruje topologię bramki.
* **Stany sygnału (`V`, `U`, `F`):** Przez fizyczną bramkę przepływają stany rezonansowe:
  * **`V` (*Verum* — Realizacja / Przepływ):** konstruktywny rezonans, pełna transmisja sygnału.
  * **`F` (*Falsum* — Wygaszanie / Hamowanie):** destruktywne tłumienie kolektywne (odpowiednik pustych obszarów w strukturze trójkąta Sierpińskiego). `V` i `F` są stanami naturalnie sprzężonymi biegunowo.
  * **`U` (*Undetermined / Passive* — Stan pasywny energetycznie):** nie tylko nieoznaczoność logiczna, lecz realny stan fizyczny braku sprzężenia / równowagi pasywnej (próg przejściowy między rezonansem a tłumieniem).

---

## 2. Dlaczego `{V, U, F}` zamiast `(1, 1/2, 0)` lub `(1, 0, -1)`?
Zastosowanie zapisu liczbowego `(1, 1/2, 0)` lub `(1, 0, -1)` jest klasycznym **„skrótem przez ZFC”**, który przemyca do logiki strukturę ciała liczb rzeczywistych $\mathbb{R}$:

1. Sugeruje **porównywalność (porządek liniowy)** stanów ($0 < 1/2 < 1$ lub $-1 < 0 < 1$).
2. Sugeruje możliwość **dodawania i mnożenia** wartości logicznych (np. $\frac{1}{2} + \frac{1}{2} = 1$).

W systemie **`LMTRIV-RPN`** posługujemy się wyłącznie czystymi symbolami **`{V, U, F}`**:

* Stan `U` **nie leży „w połowie drogi”** między `V` a `F` w sensie arytmetycznym — jest stanem ortogonalnym (pasywnym energetycznie).
* Wprowadzenie jakiejkolwiek arytmetyki zmiennoprzecinkowej (`0.5`) wewnątrz jądra traktowane jest jako błąd krytyczny (`SemanticLeakageError`).

---

## 3. Mereologiczne Falki Haara i Gabora
Wielowartościową logikę Bolesława Sobocińskiego traktujemy jako **system złożony, rozkładalny na elementarne impulsy falkowe**. Aby jednak uniknąć przemycania całek Lebesgue’a na przestrzeni $L^2(\mathbb{R})$ (czyli aparatu ZFC), definiujemy **Mereologiczne Falki Haara i Gabora** jako czysto dyskretne, reistyczne sekwencje przejść między konkretami:

* **Mereologiczna Falka Haara:** elementarny, dyskretny skok biegunowy między stanami sprzężonymi `V` $\leftrightarrow$ `F`.
* **Mereologiczna Falka Gabora:** trynarna realizacja falki Haara, w której stan **`U`** (pasywny energetycznie) pełni funkcję fizycznego okna lokalizacji w czasie i częstotliwości, umożliwiając składanie złożonych impulsów bez odwoływania się do ciągłej funkcji Gaussa.

---

## 4. RPN, Rola `SWAP` i Problem Zasięgu Kwantyfikatora $\Pi$

### 4.1. Dlaczego RPN zamiast historycznej notacji Leśniewskiego?

1. Oryginalna notacja klamerkowo-kropkowa Leśniewskiego jest skrajnie nieczytelna i stanowiła jedną z głównych barier historycznych blokujących wejście Prototetyki do głównego nurtu informatyki.
2. **Odwrotna Notacja Polska (RPN)** jest natywna dla maszyn obliczeniowych, eliminuje nawiasy i odpowiada fizycznej przyczynowości: najpierw na wejściach układu pojawiają się konkretne sygnały (`p`, `q`), a dopiero na końcu wiąże je bramka/funktor (`E`).

### 4.2. Wielowarstwowa rola kombinatora `SWAP`
Zadaniem kombinatora `SWAP` w naszym rachunku **nie jest prosta zamiana kolejności argumentów** (tę można uzyskać operatorem odwrotnym, np. `B` dla `C_imp`). **`SWAP` służy do łączenia niezależnych strumieni operatorów**:

* Pozwala odłożyć wartość na drugą warstwę stosu (rejestr przesuwny) i powrócić do niej dopiero po zakończeniu ciągu operacji wykonywanych na wierzchu stosu.
* W rachunku bezkwantyfikatorowym (kombinatorycznym) mechanizm ten **eliminuje problem zasięgu wiązania kwantyfikatora ogólnego $\Pi$**, pozwalając zapisać złożone wyprowadzenia jako płaski, lokalny strumień inskrypcji.
* *(Uwaga audytowa: w obecnej wersji `v0.2.0` kwantyfikator `@var Π` pozostaje dostępny dla kwantyfikacji po nazwach konkretów w Ontologii i Mereologii, natomiast w docelowej architekturze `v0.3.0+` parser AST ma zostać zredukowany do czystego, wielowarstwowego automatu stosowego).*

---

## 5. Równoważność `E`, Niezupełność Układu Otwartego i Twierdzenie Słupeckiego

1. **Trynarność jako konsekwencja Równoważności `E`:** Mimo że Leśniewski historycznie pracował w logice dwuwartościowej, sama struktura równoważności prowadzi do trzeciej wartości (`Nie-Prawda i Nie-Fałsz`): zaprzeczenie stanu określonego nie musi przerzucać układu w stan przeciwny, lecz otwiera przestrzeń niezdeterminowaną `U`.
2. **Układ otwarty a niezupełność:** Logika Leśniewskiego jest z założenia **układem otwartym** — w każdej chwili można dopisać do Zeszytu Tez nowe poprawne definicje (`Def`) i twierdzenia. Otwartość ta pociąga za sobą niezupełność w sensie Gödla: zdanie, które na danym etapie wzrostu Zeszytu Tez nie zostało jeszcze wyprowadzone ani obalone, nie jest „ukrytą prawdą platońską”, lecz posiada w systemie **obiektywny stan `U`**.
3. **Bramka interferencyjna `S_int` (odpowiednik funktora Słupeckiego):** Zgodnie z twierdzeniem Jerzego Słupeckiego (1936), w logice trynarnej z samej równoważności `E` nie da się wygenerować stanu `U` wyłącznie z czystych biegunów `V` i `F` bez dodatkowego operatora. W **`LMTRIV-RPN`** rolę tę pełni pierwotny funktor fizycznej superpozycji falowej **`S_int`** (`V F S_int = U`), który wyprowadza stan `U` jako rezultat interferencji dwóch przeciwnych biegunów `V` i `F`.
4. **Ekstensjonalność (`Ext`) w logice trynarnej:** Równoważność `p q E` przyjmuje wartość `V` **wyłącznie** wtedy, gdy `p` i `q` mają identyczny stan (`V V E = V`, `U U E = V`, `F F E = V`). Dla pary `(V, U)` wynikiem jest `U` (czyli nie-teza). Dzięki temu dyrektywa ekstensjonalności `Ext` zachowuje pełną niesprzeczność pod warunkiem, że wymaga jako przesłanki **udowodnionej tezy o wartości `V`** w Zeszycie Tez.

---

## 6. Katalog Weryfikowanych Lematów vs „Wyrocznia” ZFC
W docelowej architekturze **`LMTRIV-RPN`**:

* **Żadne tabele prawdy nie są zakodowane jako arbitralne wyrocznie modelowe** z zewnątrz systemu.
* Zestawy przejść dla funktorów (matryce bramek `[2 × 2]`) traktowane są jako **skompilowane, wcześniej udowodnione twierdzenia (lematy)**, przechowywane w otwartym katalogu zwalidowanych plików.
* Wszelkie „skróty przez ZFC” lub Pythonowy typ `bool` (`True`/`False`) wykryte podczas audytu w warstwie jądra (`core/`) są uznawane za defekty architektoniczne i podlegają eliminacji zgodnie z harmonogramem w [TODO.md](TODO.md).

<!-- End of ARCHITECTURAL_MANIFESTO.pl.md -->
