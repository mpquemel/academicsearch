# Academic Search Explorer — User Manual

**Version 1.0.0** · Author: **Melhym Quemel** — <mpquemel@gmail.com> · [Project page](https://github.com/mpquemel/academicsearch)

## 1. Description

**Academic Search Explorer** (`academicsearch`) is an NVDA add-on that speeds up academic, legal and scientific research by sending a search term straight to parameterized web services in your default browser.

It offers a search dialog with **6 categories** and **55 services** — AI assistants, scientific databases, legal sources, statistics and health data, advanced search (dorks) and productivity tools — and opens the right search page with the term already encoded, so you never have to retype it.

With a single shortcut you can:

- Open the search dialog and pick a category (for example *Law and legislation*).
- Choose a service (for example *STF Jurisprudence* or *Google Scholar*) and press **Enter** — the browser opens the results page with your term.
- For services that do not accept a term in the URL (for example *ChatGPT* or *ZeroGPT*), open the service home page with the term field not required.

## 2. Requirements

- **NVDA 2026.1 or later** (Python 3.13, 64-bit).
- **Windows 10 or later**.
- A **default web browser** set in Windows (the service page opens there).
- **Internet connection** to load the page in the browser (the add-on itself makes no network calls).

## 3. Installation

1. Download the `academicSearch-1.0.0.nvda-addon` package.
2. Open the file directly, or go to **NVDA menu → Tools → Add-on Store → Install from external source** and select the downloaded file.
3. Confirm the installation prompt and restart NVDA when asked.
4. Press **NVDA+Shift+P** to open the search dialog.

To remove it later: **NVDA menu → Tools → Add-on Store → Installed add-ons → Academic Search Explorer → Remove**.

## 4. Commands and Keyboard Shortcuts

| Shortcut | Category | Action |
|---|---|---|
| **NVDA+Shift+P** | Academic Search | Opens the **Academic Search Explorer** dialog. |

Inside the dialog:

| Shortcut | Control |
|---|---|
| **Alt+T** | Search term field |
| **Alt+C** | Category drop-down list |
| **Alt+S** | List of available services |
| **Alt+P** | Search button |
| **Alt+O** | Close button |
| **Enter** | In the term field, runs the search; in the list, double-click (Enter) opens the selected service |
| **Escape** | Closes the dialog |

You can change the global gesture in **NVDA menu → Preferences → Input Gestures → Academic Search**.

## 5. Step-by-step usage

1. Press **NVDA+Shift+P**. The dialog opens with the focus in the search term field.
2. Type the term, for example `responsabilidade civil inteligência artificial`.
3. Press **Alt+C** and choose a category, for example *Law and legislation*.
4. Press **Alt+S** and move with the arrow keys to the service, for example *STF Jurisprudence*.
5. Press **Enter** (or **Alt+P**). The browser opens the results page with the term already encoded.

> **Tip.** While you move in the services list, NVDA reads the name of each service. Services that do not accept a search term in the URL are marked **"opens home page"**; for those, you do not need to type a term — the service home page is opened.

> **Note.** After you press Enter, the dialog closes and NVDA announces which service is being opened, for example `Opening search for STF Jurisprudence`.

### 5.1 Example: searching a legal thesis in three bases

1. **NVDA+Shift+P** → type `dano moral arbitramento` → category *Law and legislation* → service *STF Jurisprudence* → **Enter**.
2. Press **NVDA+Shift+P** again → term is already there? Retype it → category *Scientific bases and repositories* → service *SciELO (Scientific Articles)* → **Enter**.
3. Repeat for *Google Scholar*.

> **Tip.** If you start a search with an empty term on a service that needs a term, the add-on says `Type a search term before searching.` and does not open anything.

### 5.2 Services without direct search

10 of the 55 services do not accept a search term in the URL: they are listed as **"opens home page"** and open the service page directly (the term field is not required):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (AI Detector), Writer AI Detector, Ahrefs AI Humanizer, OCR Image to Text, Grafiati (ABNT Referencer)

## 6. Categories and Services (55 services)

### Academic AI (10 services)

Perplexity AI, Consensus AI, SciSpace (Topics), SciSpace (Paraphrase), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Scientific Databases and Repositories (18 services)

Google Scholar, SciELO (Scientific Articles), SciELO (Review Articles), SciELO Books, CAPES Journals Portal, Brazilian Digital Library (BDTD), USP Journals, UniCesumar Journals, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Law and Legislation (5 services)

Jusbrasil / Jus IA, STF Jurisprudence, LexML Brazil, Federal Standards, JusDh (Human Rights).

### Statistics and Health Data (9 services)

IBGE General, IBGE Library, IPEA Portal, PubMed, JAMA Network, BVS Health, BVS Health Economics, CDC Wonder / VAERS, MeSH Descriptors.

### Advanced Search and Dorks (7 services)

Google Drive Academic Dork, Google PDF Dork, FilePursuit Ebooks, Google Academic Exams, Docero (PDF Base), Internet Archive, Project Gutenberg.

### Productivity Tools (6 services)

ZeroGPT (AI Detector), Writer AI Detector, Ahrefs AI Humanizer, OCR Image to Text, Grafiati (ABNT Referencer), Brazilian ISBN Agency.

## 7. Configuration

There is no settings panel: the add-on works with the built-in catalog. The global shortcut can be changed in **NVDA menu → Preferences → Input Gestures → Academic Search**. Categories and services are shown in the language of your NVDA (the catalog has translations in 17 languages).

## 8. Privacy

The add-on makes **no network request itself**. It reads the term you typed, builds the URL of the selected service and hands it to your default browser. What happens after that is between the browser and the service page, exactly as if you had typed the search there.

## 9. Troubleshooting

- **"Error: academic services database unavailable."** — the built-in catalog file is missing or invalid; reinstall the add-on.
- **"Select a valid search service."** — no service is selected in the list; move with the arrow keys and try again.
- **"Type a search term before searching."** — the service needs a term; type it or choose a service marked "opens home page".
- **"The selected service has an invalid URL."** — the catalog entry is damaged; reinstall the add-on.
- **"Could not open the browser."** — Windows has no default browser configured or the browser failed; set a default browser and try again.
- **The dialog does not open** — check that the add-on is enabled and that another dialog is not waiting to be closed.

## 10. Version History

### 1.0.0

- Initial release with 6 categories and 55 services.
- Search dialog with term, category and service selection; Enter to search.
- Services without direct URL search are marked and open the home page.
- Interface and manual translated into 17 languages.

## 11. License

GPL v2 — same license as NVDA.

## 12. Credits

- Author: Melhym Quemel — <mpquemel@gmail.com>
