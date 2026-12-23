# Academic Search Explorer — Användarhandbok

**Version 1.0.0** · Författare: **Melhym Quemel** — <mpquemel@gmail.com> · [Projektsida](https://github.com/mpquemel/academicsearch)

## 1. Beskrivning

**Academic Search Explorer** (`academicsearch`) är ett NVDA-tillägg som snabbar upp akademisk, juridisk och vetenskaplig informationssökning genom att skicka en sökterm direkt till parametriserade webbtjänster i din standardwebbläsare.

Det erbjuder en sökdialog med **6 kategorier** och **55 tjänster** — AI-assistenter, vetenskapliga databaser, juridiska källor, statistik- och hälsodata, avancerad sökning (dorks) och produktivitetsverktyg — och öppnar rätt söksida med söktermen redan kodad, så att du aldrig behöver skriva om den.

Med ett enda kortkommando kan du:

- Öppna sökdialogen och välja en kategori (till exempel *Juridik och lagstiftning*).
- Välja en tjänst (till exempel *STF Rättspraxis* eller *Google Scholar*) och trycka på **Enter** — webbläsaren öppnar resultatsidan med din sökterm.
- För tjänster som inte tar emot en sökterm i URL:en (till exempel *ChatGPT* eller *ZeroGPT*), öppna tjänstens startsida utan att söktermsfältet krävs.

## 2. Krav

- **NVDA 2026.1 eller senare** (Python 3.13, 64-bit).
- **Windows 10 eller senare**.
- En **standardwebbläsare** inställd i Windows (tjänstens sida öppnas där).
- **Internetanslutning** för att ladda sidan i webbläsaren (tillägget självt gör inga nätverksanrop).

## 3. Installation

1. Ladda ner paketet `academicSearch-1.0.0.nvda-addon`.
2. Öppna filen direkt, eller gå till **NVDA-menyn → Verktyg → Tilläggsbutik → Installera från extern källa** och välj den nedladdade filen.
3. Bekräfta installationsfrågan och starta om NVDA när du uppmanas.
4. Tryck på **NVDA+Shift+P** för att öppna sökdialogen.

För att ta bort tillägget senare: **NVDA-menyn → Verktyg → Tilläggsbutik → Installerade tillägg → Academic Search Explorer → Ta bort**.

## 4. Kommandon och kortkommandon

| Kortkommando | Kategori | Åtgärd |
|---|---|---|
| **NVDA+Shift+P** | Akademisk sökning | Öppnar dialogen **Academic Search Explorer**. |

Inuti dialogen:

| Kortkommando | Kontroll |
|---|---|
| **Alt+T** | Fält för sökterm |
| **Alt+C** | Rullgardinslista för kategori |
| **Alt+S** | Lista över tillgängliga tjänster |
| **Alt+P** | Knappen Sök |
| **Alt+O** | Knappen Stäng |
| **Enter** | I söktermsfältet körs sökningen; i listan öppnar dubbelklick (Enter) den valda tjänsten |
| **Escape** | Stänger dialogen |

Du kan ändra den globala gesten i **NVDA-menyn → Inställningar → Inmatningsgester → Akademisk sökning**.

## 5. Steg-för-steg-användning

1. Tryck på **NVDA+Shift+P**. Dialogen öppnas med fokus i söktermsfältet.
2. Skriv söktermen, till exempel `responsabilidade civil inteligência artificial`.
3. Tryck på **Alt+C** och välj en kategori, till exempel *Juridik och lagstiftning*.
4. Tryck på **Alt+S** och förflytta dig med piltangenterna till tjänsten, till exempel *STF Rättspraxis*.
5. Tryck på **Enter** (eller **Alt+P**). Webbläsaren öppnar resultatsidan med söktermen redan kodad.

> **Tips.** Medan du navigerar i tjänstelistan läser NVDA upp namnet på varje tjänst. Tjänster som inte tar emot en sökterm i URL:en är märkta **"öppnar startsidan"**; för dessa behöver du inte skriva någon sökterm — tjänstens startsida öppnas.

> **Obs.** När du trycker på Enter stängs dialogen och NVDA meddelar vilken tjänst som öppnas, till exempel `Öppnar sökning för STF Rättspraxis`.

### 5.1 Exempel: söka en juridisk tes i tre databaser

1. **NVDA+Shift+P** → skriv `dano moral arbitramento` → kategori *Juridik och lagstiftning* → tjänst *STF Rättspraxis* → **Enter**.
2. Tryck på **NVDA+Shift+P** igen → finns söktermen redan där? Skriv om den → kategori *Vetenskapliga databaser och arkiv* → tjänst *SciELO (Vetenskapliga artiklar)* → **Enter**.
3. Upprepa för *Google Scholar*.

> **Tips.** Om du startar en sökning med tom sökterm i en tjänst som kräver en sökterm säger tillägget `Skriv en sökterm innan du söker.` och öppnar ingenting.

### 5.2 Tjänster utan direktsökning

10 av de 55 tjänsterna tar inte emot någon sökterm i URL:en: de listas som **"öppnar startsidan"** och öppnar tjänstens sida direkt (söktermsfältet krävs inte):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (AI-detektor), Writer AI-detektor, Ahrefs AI-humaniserare, OCR Bild till text, Grafiati (ABNT-referensverktyg)

## 6. Kategorier och tjänster (55 tjänster)

### Akademisk AI (10 tjänster)

Perplexity AI, Consensus AI, SciSpace (Ämnen), SciSpace (Parafrasering), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Vetenskapliga databaser och arkiv (18 tjänster)

Google Scholar, SciELO (Vetenskapliga artiklar), SciELO (Översiktsartiklar), SciELO Böcker, CAPES Tidskriftsportal, Brasilianska digitala biblioteket (BDTD), USP Tidskrifter, UniCesumar Tidskrifter, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Forskning, OpenAIRE Europe, WorldCat.

### Juridik och lagstiftning (5 tjänster)

Jusbrasil / Jus IA, STF Rättspraxis, LexML Brasilien, Federala normer, JusDh (Mänskliga rättigheter).

### Statistik och hälsodata (9 tjänster)

IBGE Allmänt, IBGE Bibliotek, IPEA Portal, PubMed, JAMA Network, BVS Hälsa, BVS Hälsoekonomi, CDC Wonder / VAERS, MeSH-deskriptorer.

### Avancerad sökning och dorks (7 tjänster)

Google Drive Akademisk Dork, Google PDF Dork, FilePursuit E-böcker, Google Akademiska prov, Docero (PDF-databas), Internet Archive, Project Gutenberg.

### Produktivitetsverktyg (6 tjänster)

ZeroGPT (AI-detektor), Writer AI-detektor, Ahrefs AI-humaniserare, OCR Bild till text, Grafiati (ABNT-referensverktyg), Brasilianska ISBN-byrån.

## 7. Konfiguration

Det finns ingen inställningspanel: tillägget fungerar med den inbyggda katalogen. Det globala kortkommandot kan ändras i **NVDA-menyn → Inställningar → Inmatningsgester → Akademisk sökning**. Kategorier och tjänster visas på ditt NVDA-språk (katalogen har översättningar på 17 språk).

## 8. Integritet

Tillägget gör **inga egna nätverksförfrågningar**. Det läser söktermen du skrev in, bygger URL:en för den valda tjänsten och skickar den till din standardwebbläsare. Vad som händer därefter sker mellan webbläsaren och tjänstens sida, precis som om du hade skrivit in sökningen där.

## 9. Felsökning

- **"Fel: databasen för akademiska tjänster är otillgänglig."** — den inbyggda katalogfilen saknas eller är ogiltig; installera om tillägget.
- **"Välj en giltig söktjänst."** — ingen tjänst är vald i listan; förflytta dig med piltangenterna och försök igen.
- **"Skriv en sökterm innan du söker."** — tjänsten kräver en sökterm; skriv in den eller välj en tjänst märkt "öppnar startsidan".
- **"Den valda tjänsten har en ogiltig URL."** — katalogposten är skadad; installera om tillägget.
- **"Kunde inte öppna webbläsaren."** — Windows har ingen standardwebbläsare konfigurerad eller webbläsaren misslyckades; ange en standardwebbläsare och försök igen.
- **Dialogen öppnas inte** — kontrollera att tillägget är aktiverat och att ingen annan dialog väntar på att stängas.

## 10. Versionshistorik

### 1.0.0

- Första utgåvan med 6 kategorier och 55 tjänster.
- Sökdialog med val av sökterm, kategori och tjänst; Enter för att söka.
- Tjänster utan direkt URL-sökning är markerade och öppnar startsidan.
- Gränssnitt och handbok översatta till 17 språk.

## 11. Licens

GPL v2 — samma licens som NVDA.

## 12. Medverkande

- Författare: Melhym Quemel — <mpquemel@gmail.com>
