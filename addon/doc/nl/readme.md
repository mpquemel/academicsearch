# Academic Search Explorer — Gebruikershandleiding

**Versie 1.0.0** · Auteur: **Melhym Quemel** — <mpquemel@gmail.com> · [Projectpagina](https://github.com/mpquemel/academicsearch)

## 1. Beschrijving

**Academic Search Explorer** (`academicsearch`) is een NVDA-add-on die academisch, juridisch en wetenschappelijk onderzoek versnelt door een zoekterm rechtstreeks naar geparametriseerde webdiensten in uw standaardbrowser te sturen.

De add-on biedt een zoekdialoogvenster met **6 categorieën** en **55 diensten** — AI-assistenten, wetenschappelijke databases, juridische bronnen, statistieken en gezondheidsgegevens, geavanceerd zoeken (dorks) en productiviteitshulpmiddelen — en opent de juiste zoekpagina met de term al gecodeerd, zodat u deze nooit opnieuw hoeft in te typen.

Met één enkele sneltoets kunt u:

- Het zoekdialoogvenster openen en een categorie kiezen (bijvoorbeeld *Recht en wetgeving*).
- Een dienst kiezen (bijvoorbeeld *STF Jurisprudentie* of *Google Scholar*) en op **Enter** drukken — de browser opent de resultatenpagina met uw zoekterm.
- Voor diensten die geen zoekterm in de URL accepteren (bijvoorbeeld *ChatGPT* of *ZeroGPT*), de startpagina van de dienst openen zonder dat het zoektermveld verplicht is.

## 2. Vereisten

- **NVDA 2026.1 of hoger** (Python 3.13, 64-bit).
- **Windows 10 of hoger**.
- Een **standaardwebbrowser** ingesteld in Windows (de pagina van de dienst wordt daarin geopend).
- **Internetverbinding** om de pagina in de browser te laden (de add-on zelf doet geen netwerkaanvragen).

## 3. Installatie

1. Download het pakket `academicSearch-1.0.0.nvda-addon`.
2. Open het bestand rechtstreeks, of ga naar **NVDA-menu → Extra → Add-on Store → Installeren vanuit externe bron** en selecteer het gedownloade bestand.
3. Bevestig de installatievraag en start NVDA opnieuw wanneer daarom wordt gevraagd.
4. Druk op **NVDA+Shift+P** om het zoekdialoogvenster te openen.

Om de add-on later te verwijderen: **NVDA-menu → Extra → Add-on Store → Geïnstalleerde add-ons → Academic Search Explorer → Verwijderen**.

## 4. Opdrachten en sneltoetsen

| Sneltoets | Categorie | Actie |
|---|---|---|
| **NVDA+Shift+P** | Academisch zoeken | Opent het dialoogvenster **Academic Search Explorer**. |

Binnen het dialoogvenster:

| Sneltoets | Besturingselement |
|---|---|
| **Alt+T** | Zoektermveld |
| **Alt+C** | Keuzelijst voor categorieën |
| **Alt+S** | Lijst met beschikbare diensten |
| **Alt+P** | Knop Zoeken |
| **Alt+O** | Knop Sluiten |
| **Enter** | Voert in het zoektermveld de zoekopdracht uit; in de lijst opent dubbelklikken (Enter) de geselecteerde dienst |
| **Escape** | Sluit het dialoogvenster |

U kunt het algemene invoercommando wijzigen via **NVDA-menu → Opties → Invoercommando's → Academisch zoeken**.

## 5. Stapsgewijs gebruik

1. Druk op **NVDA+Shift+P**. Het dialoogvenster wordt geopend met de focus in het zoektermveld.
2. Typ de zoekterm, bijvoorbeeld `responsabilidade civil inteligência artificial`.
3. Druk op **Alt+C** en kies een categorie, bijvoorbeeld *Recht en wetgeving*.
4. Druk op **Alt+S** en navigeer met de pijltoetsen naar de dienst, bijvoorbeeld *STF Jurisprudentie*.
5. Druk op **Enter** (of **Alt+P**). De browser opent de resultatenpagina met de zoekterm al gecodeerd.

> **Tip.** Terwijl u door de dienstenlijst beweegt, leest NVDA de naam van elke dienst voor. Diensten die geen zoekterm in de URL accepteren, zijn gemarkeerd met **"opent startpagina"**; hiervoor hoeft u geen zoekterm in te typen — de startpagina van de dienst wordt geopend.

> **Opmerking.** Nadat u op Enter hebt gedrukt, wordt het dialoogvenster gesloten en kondigt NVDA aan welke dienst wordt geopend, bijvoorbeeld `Zoekopdracht openen voor STF Jurisprudentie`.

### 5.1 Voorbeeld: een juridische stelling zoeken in drie databases

1. **NVDA+Shift+P** → typ `dano moral arbitramento` → categorie *Recht en wetgeving* → dienst *STF Jurisprudentie* → **Enter**.
2. Druk opnieuw op **NVDA+Shift+P** → staat de term er al? Typ deze opnieuw → categorie *Wetenschappelijke databases en repositories* → dienst *SciELO (Wetenschappelijke artikelen)* → **Enter**.
3. Herhaal dit voor *Google Scholar*.

> **Tip.** Als u een zoekopdracht start met een leeg zoektermveld bij een dienst die een term vereist, meldt de add-on `Typ een zoekterm voordat u zoekt.` en wordt er niets geopend.

### 5.2 Diensten zonder direct zoeken

10 van de 55 diensten accepteren geen zoekterm in de URL: ze worden weergegeven als **"opent startpagina"** en openen rechtstreeks de pagina van de dienst (het zoektermveld is niet verplicht):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (AI-detector), Writer AI-detector, Ahrefs AI-humanizer, OCR Afbeelding naar tekst, Grafiati (ABNT-referentiegenerator)

## 6. Categorieën en diensten (55 diensten)

### Academische AI (10 diensten)

Perplexity AI, Consensus AI, SciSpace (Onderwerpen), SciSpace (Parafraseren), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Wetenschappelijke databases en repositories (18 diensten)

Google Scholar, SciELO (Wetenschappelijke artikelen), SciELO (Overzichtsartikelen), SciELO Boeken, CAPES Tijdschriftenportaal, Braziliaanse Digitale Bibliotheek (BDTD), USP Tijdschriften, UniCesumar Tijdschriften, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Onderzoek, OpenAIRE Europa, WorldCat.

### Recht en wetgeving (5 diensten)

Jusbrasil / Jus IA, STF Jurisprudentie, LexML Brazilië, Federale normen, JusDh (Mensenrechten).

### Statistieken en gezondheidsgegevens (9 diensten)

IBGE Algemeen, IBGE Bibliotheek, IPEA Portaal, PubMed, JAMA Network, BVS Gezondheid, BVS Gezondheidseconomie, CDC Wonder / VAERS, MeSH-descriptoren.

### Geavanceerd zoeken en dorks (7 diensten)

Google Drive Academische Dork, Google PDF Dork, FilePursuit E-books, Google Academische Examens, Docero (PDF-database), Internet Archive, Project Gutenberg.

### Productiviteitshulpmiddelen (6 diensten)

ZeroGPT (AI-detector), Writer AI-detector, Ahrefs AI-humanizer, OCR Afbeelding naar tekst, Grafiati (ABNT-referentiegenerator), Braziliaans ISBN-agentschap.

## 7. Configuratie

Er is geen instellingenpaneel: de add-on werkt met de ingebouwde catalogus. De algemene sneltoets kan worden gewijzigd via **NVDA-menu → Opties → Invoercommando's → Academisch zoeken**. Categorieën en diensten worden weergegeven in de taal van uw NVDA (de catalogus bevat vertalingen in 17 talen).

## 8. Privacy

De add-on doet zelf **geen enkel netwerkverzoek**. De add-on leest de ingetypte zoekterm, stelt de URL van de geselecteerde dienst samen en geeft deze door aan uw standaardbrowser. Wat daarna gebeurt, vindt plaats tussen de browser en de pagina van de dienst, precies alsof u de zoekopdracht daar zelf had ingetypt.

## 9. Probleemoplossing

- **"Fout: database met academische diensten niet beschikbaar."** — het ingebouwde catalogusbestand ontbreekt of is ongeldig; installeer de add-on opnieuw.
- **"Selecteer een geldige zoekdienst."** — er is geen dienst geselecteerd in de lijst; navigeer met de pijltoetsen en probeer het opnieuw.
- **"Typ een zoekterm voordat u zoekt."** — de dienst vereist een zoekterm; typ deze in of kies een dienst met de markering "opent startpagina".
- **"De geselecteerde dienst heeft een ongeldige URL."** — het catalogusitem is beschadigd; installeer de add-on opnieuw.
- **"Kan de browser niet openen."** — Windows heeft geen standaardbrowser ingesteld of de browser gaf een fout; stel een standaardbrowser in en probeer het opnieuw.
- **Het dialoogvenster wordt niet geopend** — controleer of de add-on is ingeschakeld en of er geen ander dialoogvenster openstaat dat eerst moet worden gesloten.

## 10. Versiegeschiedenis

### 1.0.0

- Eerste uitgave met 6 categorieën en 55 diensten.
- Zoekdialoogvenster met keuze voor zoekterm, categorie en dienst; Enter om te zoeken.
- Diensten zonder direct zoeken via URL worden gemarkeerd en openen de startpagina.
- Interface en handleiding vertaald in 17 talen.

## 11. Licentie

GPL v2 — dezelfde licentie als NVDA.

## 12. Erkenningen

- Auteur: Melhym Quemel — <mpquemel@gmail.com>
