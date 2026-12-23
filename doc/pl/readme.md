# Academic Search Explorer — Podręcznik użytkownika

**Wersja 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Strona projektu](https://github.com/mpquemel/academicsearch)

## 1. Opis

**Academic Search Explorer** (`academicsearch`) to dodatek dla NVDA, który przyspiesza badania akademickie, prawne i naukowe, wysyłając wyszukiwane hasło bezpośrednio do sparametryzowanych usług internetowych w domyślnej przeglądarce.

Oferuje okno dialogowe wyszukiwania z **6 kategoriami** i **55 usługami** — asystentami AI, bazami naukowymi, źródłami prawnymi, danymi statystycznymi i zdrowotnymi, wyszukiwaniem zaawansowanym (dorks) oraz narzędziami produktywności — i otwiera właściwą stronę wyszukiwania z już zakodowanym hasłem, dzięki czemu nie trzeba go ponownie wpisywać.

Za pomocą jednego skrótu możesz:

- Otworzyć okno dialogowe wyszukiwania i wybrać kategorię (na przykład *Prawo i ustawodawstwo*).
- Wybrać usługę (na przykład *Orzecznictwo STF* lub *Google Scholar*) i nacisnąć **Enter** — przeglądarka otworzy stronę wyników z Twoim hasłem.
- W przypadku usług, które nie przyjmują hasła w adresie URL (na przykład *ChatGPT* lub *ZeroGPT*), otworzyć stronę główną usługi bez konieczności wypełniania pola hasła.

## 2. Wymagania

- **NVDA 2026.1 lub nowsza** (Python 3.13, 64-bit).
- **Windows 10 lub nowszy**.
- **Domyślna przeglądarka internetowa** ustawiona w systemie Windows (to w niej otwiera się strona usługi).
- **Połączenie z internetem** w celu załadowania strony w przeglądarce (sam dodatek nie wykonuje żadnych połączeń sieciowych).

## 3. Instalacja

1. Pobierz pakiet `academicSearch-1.0.0.nvda-addon`.
2. Otwórz plik bezpośrednio lub przejdź do **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstaluj ze źródła zewnętrznego** i wybierz pobrany plik.
3. Potwierdź instalację i uruchom ponownie NVDA, gdy pojawi się taki komunikat.
4. Naciśnij **NVDA+Shift+P**, aby otworzyć okno dialogowe wyszukiwania.

Aby później usunąć dodatek: **Menu NVDA → Narzędzia → Sklep z dodatkami → Zainstalowane dodatki → Academic Search Explorer → Usuń**.

## 4. Polecenia i skróty klawiszowe

| Skrót | Kategoria | Działanie |
|---|---|---|
| **NVDA+Shift+P** | Wyszukiwanie akademickie | Otwiera okno dialogowe **Academic Search Explorer**. |

Wewnątrz okna dialogowego:

| Skrót | Kontrolka |
|---|---|
| **Alt+T** | Pole wyszukiwanego hasła |
| **Alt+C** | Rozwijana lista kategorii |
| **Alt+S** | Lista dostępnych usług |
| **Alt+P** | Przycisk Szukaj |
| **Alt+O** | Przycisk Zamknij |
| **Enter** | W polu hasła uruchamia wyszukiwanie; na liście podwójne kliknięcie (Enter) otwiera wybraną usługę |
| **Escape** | Zamyka okno dialogowe |

Możesz zmienić globalny gest w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Wyszukiwanie akademickie**.

## 5. Korzystanie krok po kroku

1. Naciśnij **NVDA+Shift+P**. Otworzy się okno dialogowe z fokusem ustawionym w polu wyszukiwanego hasła.
2. Wpisz hasło, na przykład `responsabilidade civil inteligência artificial`.
3. Naciśnij **Alt+C** i wybierz kategorię, na przykład *Prawo i ustawodawstwo*.
4. Naciśnij **Alt+S** i przejdź klawiszami strzałek do wybranej usługi, na przykład *Orzecznictwo STF*.
5. Naciśnij **Enter** (lub **Alt+P**). Przeglądarka otworzy stronę wyników z już zakodowanym hasłem.

> **Wskazówka.** Podczas poruszania się po liście usług NVDA odczytuje nazwę każdej z nich. Usługi, które nie przyjmują wyszukiwanego hasła w adresie URL, są oznaczone jako **"otwiera stronę główną"**; w ich przypadku nie trzeba wpisywać hasła — otwierana jest strona główna usługi.

> **Uwaga.** Po naciśnięciu klawisza Enter okno dialogowe zamyka się, a NVDA oznajmia, która usługa jest otwierana, na przykład `Otwieranie wyszukiwania w Orzecznictwo STF`.

### 5.1 Przykład: wyszukiwanie tezy prawnej w trzech bazach

1. **NVDA+Shift+P** → wpisz `dano moral arbitramento` → kategoria *Prawo i ustawodawstwo* → usługa *Orzecznictwo STF* → **Enter**.
2. Naciśnij ponownie **NVDA+Shift+P** → hasło nadal tam jest? Wpisz je ponownie → kategoria *Bazy naukowe i repozytoria* → usługa *SciELO (Artykuły naukowe)* → **Enter**.
3. Powtórz dla *Google Scholar*.

> **Wskazówka.** Jeśli uruchomisz wyszukiwanie z pustym hasłem w usłudze wymagającej hasła, dodatek powie `Wpisz wyszukiwane hasło przed rozpoczęciem wyszukiwania.` i niczego nie otworzy.

### 5.2 Usługi bez bezpośredniego wyszukiwania

10 z 55 usług nie przyjmuje wyszukiwanego hasła w adresie URL: są one oznaczone jako **"otwiera stronę główną"** i otwierają stronę usługi bezpośrednio (pole hasła nie jest wymagane):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Detektor AI), Writer AI Detector, Ahrefs AI Humanizer, OCR Obraz na tekst, Grafiati (Generator bibliografii ABNT)

## 6. Kategorie i usługi (55 usług)

### Akademicka AI (10 usług)

Perplexity AI, Consensus AI, SciSpace (Tematy), SciSpace (Parafraza), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bazy naukowe i repozytoria (18 usług)

Google Scholar, SciELO (Artykuły naukowe), SciELO (Artykuły przeglądowe), SciELO Książki, Portal czasopism CAPES, Brazylijska Biblioteka Cyfrowa (BDTD), Czasopisma USP, Czasopisma UniCesumar, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Prawo i ustawodawstwo (5 usług)

Jusbrasil / Jus IA, Orzecznictwo STF, LexML Brazylia, Normy federalne, JusDh (Prawa człowieka).

### Dane statystyczne i zdrowotne (9 usług)

IBGE Ogólny, Biblioteka IBGE, Portal IPEA, PubMed, JAMA Network, BVS Zdrowie, BVS Ekonomika zdrowia, CDC Wonder / VAERS, Deskryptory MeSH.

### Wyszukiwanie zaawansowane i Dorks (7 usług)

Google Drive Academic Dork, Google PDF Dork, FilePursuit Ebooks, Egzaminy akademickie Google, Docero (Baza PDF), Internet Archive, Project Gutenberg.

### Narzędzia produktywności (6 usług)

ZeroGPT (Detektor AI), Writer AI Detector, Ahrefs AI Humanizer, OCR Obraz na tekst, Grafiati (Generator bibliografii ABNT), Brazylijska Agencja ISBN.

## 7. Konfiguracja

Nie ma panelu ustawień: dodatek działa z wbudowanym katalogiem. Globalny skrót można zmienić w **Menu NVDA → Ustawienia → Zdarzenia wejścia → Wyszukiwanie akademickie**. Kategorie i usługi są wyświetlane w języku Twojego NVDA (katalog zawiera tłumaczenia na 17 języków).

## 8. Prywatność

Dodatek **sam nie wysyła żadnych żądań sieciowych**. Odczytuje wpisane hasło, buduje adres URL wybranej usługi i przekazuje go do domyślnej przeglądarki. Wszystko, co dzieje się dalej, odbywa się wyłącznie między przeglądarką a stroną usługi — dokładnie tak, jakbyś wpisał wyszukiwanie bezpośrednio tam.

## 9. Rozwiązywanie problemów

- **"Błąd: baza danych usług akademickich jest niedostępna."** — wbudowany plik katalogu nie istnieje lub jest nieprawidłowy; zainstaluj dodatek ponownie.
- **"Wybierz prawidłową usługę wyszukiwania."** — żadna usługa nie jest wybrana na liście; przejdź klawiszami strzałek i spróbuj ponownie.
- **"Wpisz wyszukiwane hasło przed rozpoczęciem wyszukiwania."** — usługa wymaga hasła; wpisz je lub wybierz usługę oznaczoną jako "otwiera stronę główną".
- **"Wybrana usługa ma nieprawidłowy adres URL."** — wpis w katalogu jest uszkodzony; zainstaluj dodatek ponownie.
- **"Nie można otworzyć przeglądarki."** — system Windows nie ma skonfigurowanej domyślnej przeglądarki lub przeglądarka napotkała błąd; ustaw domyślną przeglądarkę i spróbuj ponownie.
- **Okno dialogowe się nie otwiera** — sprawdź, czy dodatek jest włączony oraz czy inne okno dialogowe nie czeka na zamknięcie.

## 10. Historia wersji

### 1.0.0

- Pierwsze wydanie z 6 kategoriami i 55 usługami.
- Okno dialogowe wyszukiwania z wyborem hasła, kategorii i usługi; klawisz Enter uruchamia wyszukiwanie.
- Usługi bez bezpośredniego wyszukiwania w adresie URL są oznaczone i otwierają stronę główną.
- Interfejs i podręcznik przetłumaczone na 17 języków.

## 11. Licencja

GPL v2 — ta sama licencja co NVDA.

## 12. Autorzy

- Autor: Melhym Quemel — <mpquemel@gmail.com>
