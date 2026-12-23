# Academic Search Explorer — Benutzerhandbuch

**Version 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektseite](https://github.com/mpquemel/academicsearch)

## 1. Beschreibung

**Academic Search Explorer** (`academicsearch`) ist eine NVDA-Erweiterung, die akademische, juristische und wissenschaftliche Recherchen beschleunigt, indem sie einen Suchbegriff direkt an parametrisierte Webdienste in Ihrem Standardbrowser sendet.

Sie bietet einen Suchdialog mit **6 Kategorien** und **55 Diensten** — KI-Assistenten, wissenschaftliche Datenbanken, juristische Quellen, Statistik- und Gesundheitsdaten, erweiterte Suche (Dorks) sowie Produktivitätswerkzeuge — und öffnet die passende Suchseite bereits mit dem kodierten Suchbegriff, sodass Sie ihn nicht erneut eingeben müssen.

Mit einer einzigen Tastenkombination können Sie:

- Den Suchdialog öffnen und eine Kategorie auswählen (zum Beispiel *Recht und Gesetzgebung*).
- Einen Dienst auswählen (zum Beispiel *STF-Rechtsprechung* oder *Google Scholar*) und **Enter** drücken — der Browser öffnet die Ergebnisseite mit Ihrem Suchbegriff.
- Bei Diensten, die keinen Suchbegriff in der URL akzeptieren (zum Beispiel *ChatGPT* oder *ZeroGPT*), die Startseite des Dienstes öffnen, ohne dass das Suchbegriffsfeld ausgefüllt werden muss.

## 2. Systemanforderungen

- **NVDA 2026.1 oder neuer** (Python 3.13, 64-bit).
- **Windows 10 oder neuer**.
- Ein in Windows festgelegter **Standard-Webbrowser** (die Seite des Dienstes wird dort geöffnet).
- **Internetverbindung**, um die Seite im Browser zu laden (die Erweiterung selbst führt keine Netzwerkaufrufe durch).

## 3. Installation

1. Laden Sie das Paket `academicSearch-1.0.0.nvda-addon` herunter.
2. Öffnen Sie die Datei direkt oder gehen Sie zu **NVDA-Menü → Extras → Add-on-Store → Aus externer Quelle installieren** und wählen Sie die heruntergeladene Datei aus.
3. Bestätigen Sie die Installationsabfrage und starten Sie NVDA neu, wenn Sie dazu aufgefordert werden.
4. Drücken Sie **NVDA+Shift+P**, um den Suchdialog zu öffnen.

Um sie später zu entfernen: **NVDA-Menü → Extras → Add-on-Store → Installierte Erweiterungen → Academic Search Explorer → Entfernen**.

## 4. Befehle und Tastenkombinationen

| Tastenkombination | Kategorie | Aktion |
|---|---|---|
| **NVDA+Shift+P** | Akademische Suche | Öffnet den Dialog **Academic Search Explorer**. |

Innerhalb des Dialogs:

| Tastenkombination | Steuerelement |
|---|---|
| **Alt+T** | Eingabefeld für den Suchbegriff |
| **Alt+C** | Kombinationsfeld für die Kategorie |
| **Alt+S** | Liste der verfügbaren Dienste |
| **Alt+P** | Schaltfläche „Suchen“ |
| **Alt+O** | Schaltfläche „Schließen“ |
| **Enter** | Startet im Eingabefeld die Suche; in der Liste öffnet ein Doppelklick (Enter) den ausgewählten Dienst |
| **Escape** | Schließt den Dialog |

Sie können die globale Eingabegeste unter **NVDA-Menü → Einstellungen → Eingaben → Akademische Suche** ändern.

## 5. Schritt-für-Schritt-Anleitung

1. Drücken Sie **NVDA+Shift+P**. Der Dialog öffnet sich mit dem Fokus im Eingabefeld für den Suchbegriff.
2. Geben Sie den Suchbegriff ein, zum Beispiel `responsabilidade civil inteligência artificial`.
3. Drücken Sie **Alt+C** und wählen Sie eine Kategorie aus, zum Beispiel *Recht und Gesetzgebung*.
4. Drücken Sie **Alt+S** und navigieren Sie mit den Pfeiltasten zum gewünschten Dienst, zum Beispiel *STF-Rechtsprechung*.
5. Drücken Sie **Enter** (oder **Alt+P**). Der Browser öffnet die Ergebnisseite bereits mit dem kodierten Suchbegriff.

> **Tipp.** Während Sie durch die Dienstliste navigieren, liest NVDA den Namen jedes Dienstes vor. Dienste, die keinen Suchbegriff in der URL akzeptieren, sind mit **„öffnet Startseite“** gekennzeichnet; für diese müssen Sie keinen Suchbegriff eingeben — es wird die Startseite des Dienstes geöffnet.

> **Hinweis.** Nachdem Sie Enter gedrückt haben, schließt sich der Dialog und NVDA sagt an, welcher Dienst geöffnet wird, zum Beispiel `Suche für STF-Rechtsprechung wird geöffnet`.

### 5.1 Beispiel: Suche nach einer juristischen These in drei Datenbanken

1. **NVDA+Shift+P** → geben Sie `dano moral arbitramento` ein → Kategorie *Recht und Gesetzgebung* → Dienst *STF-Rechtsprechung* → **Enter**.
2. Drücken Sie erneut **NVDA+Shift+P** → ist der Suchbegriff noch vorhanden? Geben Sie ihn erneut ein → Kategorie *Wissenschaftliche Datenbanken und Repositorien* → Dienst *SciELO (Wissenschaftliche Artikel)* → **Enter**.
3. Wiederholen Sie den Vorgang für *Google Scholar*.

> **Tipp.** Wenn Sie eine Suche mit leerem Suchbegriff bei einem Dienst starten, der einen Begriff erfordert, sagt die Erweiterung `Geben Sie vor der Suche einen Suchbegriff ein.` an und öffnet nichts.

### 5.2 Dienste ohne direkte Suche

10 der 55 Dienste akzeptieren keinen Suchbegriff in der URL: Sie sind mit **„öffnet Startseite“** gekennzeichnet und öffnen direkt die Seite des Dienstes (das Suchbegriffsfeld ist nicht erforderlich):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (KI-Detektor), Writer KI-Detektor, Ahrefs KI-Humanizer, OCR Bild-zu-Text, Grafiati (ABNT-Referenzierung)

## 6. Kategorien und Dienste (55 Dienste)

### Akademische KI (10 Dienste)

Perplexity AI, Consensus AI, SciSpace (Themen), SciSpace (Paraphrasieren), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Wissenschaftliche Datenbanken und Repositorien (18 Dienste)

Google Scholar, SciELO (Wissenschaftliche Artikel), SciELO (Übersichtsartikel), SciELO Bücher, CAPES-Zeitschriftenportal, Brasilianische Digitale Bibliothek (BDTD), USP-Zeitschriften, UniCesumar-Zeitschriften, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Recht und Gesetzgebung (5 Dienste)

Jusbrasil / Jus IA, STF-Rechtsprechung, LexML Brasilien, Bundesnormen, JusDh (Menschenrechte).

### Statistik- und Gesundheitsdaten (9 Dienste)

IBGE Allgemein, IBGE-Bibliothek, IPEA-Portal, PubMed, JAMA Network, BVS Gesundheit, BVS Gesundheitsökonomie, CDC Wonder / VAERS, MeSH-Deskriptoren.

### Erweiterte Suche und Dorks (7 Dienste)

Google Drive Akademischer Dork, Google PDF Dork, FilePursuit E-Books, Google Akademische Prüfungen, Docero (PDF-Datenbank), Internet Archive, Project Gutenberg.

### Produktivitätswerkzeuge (6 Dienste)

ZeroGPT (KI-Detektor), Writer KI-Detektor, Ahrefs KI-Humanizer, OCR Bild-zu-Text, Grafiati (ABNT-Referenzierung), Brasilianische ISBN-Agentur.

## 7. Konfiguration

Es gibt kein Einstellungsfenster: Die Erweiterung arbeitet mit dem integrierten Katalog. Die globale Tastenkombination lässt sich unter **NVDA-Menü → Einstellungen → Eingaben → Akademische Suche** ändern. Kategorien und Dienste werden in der Sprache Ihres NVDA angezeigt (der Katalog enthält Übersetzungen in 17 Sprachen).

## 8. Datenschutz

Die Erweiterung führt **selbst keinerlei Netzwerkanfragen** durch. Sie liest den von Ihnen eingegebenen Suchbegriff aus, erstellt die URL des ausgewählten Dienstes und übergibt sie an Ihren Standardbrowser. Alles Weitere geschieht direkt zwischen dem Browser und der Seite des Dienstes, genau so, als hätten Sie die Suche dort selbst eingegeben.

## 9. Fehlerbehebung

- **„Fehler: Datenbank für akademische Dienste nicht verfügbar.“** — die integrierte Katalogdatei fehlt oder ist ungültig; installieren Sie die Erweiterung neu.
- **„Wählen Sie einen gültigen Suchdienst aus.“** — in der Liste ist kein Dienst ausgewählt; bewegen Sie sich mit den Pfeiltasten und versuchen Sie es erneut.
- **„Geben Sie vor der Suche einen Suchbegriff ein.“** — der Dienst erfordert einen Suchbegriff; geben Sie ihn ein oder wählen Sie einen Dienst mit der Kennzeichnung „öffnet Startseite“.
- **„Der ausgewählte Dienst hat eine ungültige URL.“** — der Katalogeintrag ist beschädigt; installieren Sie die Erweiterung neu.
- **„Der Browser konnte nicht geöffnet werden.“** — unter Windows ist kein Standardbrowser festgelegt oder der Browser ist fehlgeschlagen; legen Sie einen Standardbrowser fest und versuchen Sie es erneut.
- **Der Dialog öffnet sich nicht** — prüfen Sie, ob die Erweiterung aktiviert ist und ob kein anderer Dialog noch geschlossen werden muss.

## 10. Versionsverlauf

### 1.0.0

- Erstveröffentlichung mit 6 Kategorien und 55 Diensten.
- Suchdialog mit Eingabe des Suchbegriffs sowie Auswahl von Kategorie und Dienst; Enter zum Suchen.
- Dienste ohne direkte URL-Suche sind gekennzeichnet und öffnen die Startseite.
- Benutzeroberfläche und Handbuch in 17 Sprachen übersetzt.

## 11. Lizenz

GPL v2 — dieselbe Lizenz wie NVDA.

## 12. Danksagung

- Autor: Melhym Quemel — <mpquemel@gmail.com>
