# Academic Search Explorer — Manuale utente

**Versione 1.0.0** · Autore: **Melhym Quemel** — <mpquemel@gmail.com> · [Pagina del progetto](https://github.com/mpquemel/academicsearch)

## 1. Descrizione

**Academic Search Explorer** (`academicsearch`) è un componente aggiuntivo per NVDA che velocizza la ricerca accademica, giuridica e scientifica inviando un termine di ricerca direttamente a servizi web parametrizzati nel browser predefinito.

Offre una finestra di dialogo di ricerca con **6 categorie** e **55 servizi** — assistenti di IA, banche dati scientifiche, fonti giuridiche, statistiche e dati sanitari, ricerca avanzata (dork) e strumenti di produttività — e apre la pagina di ricerca corretta con il termine già codificato, così non devi mai ridigitarlo.

Con una sola scorciatoia puoi:

- Aprire la finestra di dialogo di ricerca e scegliere una categoria (per esempio *Diritto e legislazione*).
- Scegliere un servizio (per esempio *Giurisprudenza STF* o *Google Scholar*) e premere **Enter** — il browser apre la pagina dei risultati con il tuo termine.
- Per i servizi che non accettano un termine nell'URL (per esempio *ChatGPT* o *ZeroGPT*), aprire la pagina iniziale del servizio senza che il campo del termine sia obbligatorio.

## 2. Requisiti

- **NVDA 2026.1 o successivo** (Python 3.13, 64-bit).
- **Windows 10 o successivo**.
- Un **browser web predefinito** impostato in Windows (la pagina del servizio si apre lì).
- **Connessione a Internet** per caricare la pagina nel browser (il componente aggiuntivo in sé non effettua alcuna richiesta di rete).

## 3. Installazione

1. Scarica il pacchetto `academicSearch-1.0.0.nvda-addon`.
2. Apri direttamente il file oppure vai in **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Installa da fonte esterna** e seleziona il file scaricato.
3. Conferma la richiesta di installazione e riavvia NVDA quando richiesto.
4. Premi **NVDA+Shift+P** per aprire la finestra di dialogo di ricerca.

Per rimuoverlo in seguito: **Menu NVDA → Strumenti → Store dei componenti aggiuntivi → Componenti aggiuntivi installati → Academic Search Explorer → Rimuovi**.

## 4. Comandi e scorciatoie da tastiera

| Scorciatoia | Categoria | Azione |
|---|---|---|
| **NVDA+Shift+P** | Ricerca accademica | Apre la finestra di dialogo **Academic Search Explorer**. |

All'interno della finestra di dialogo:

| Scorciatoia | Controllo |
|---|---|
| **Alt+T** | Campo del termine di ricerca |
| **Alt+C** | Elenco a discesa delle categorie |
| **Alt+S** | Elenco dei servizi disponibili |
| **Alt+P** | Pulsante Cerca |
| **Alt+O** | Pulsante Chiudi |
| **Enter** | Nel campo del termine, avvia la ricerca; nell'elenco, il doppio clic (Enter) apre il servizio selezionato |
| **Escape** | Chiude la finestra di dialogo |

Puoi modificare il gesto globale in **Menu NVDA → Preferenze → Gesti di immissione → Ricerca accademica**.

## 5. Uso passo dopo passo

1. Premi **NVDA+Shift+P**. La finestra di dialogo si apre con il focus nel campo del termine di ricerca.
2. Digita il termine, per esempio `responsabilidade civil inteligência artificial`.
3. Premi **Alt+C** e scegli una categoria, per esempio *Diritto e legislazione*.
4. Premi **Alt+S** e spostati con i tasti freccia fino al servizio, per esempio *Giurisprudenza STF*.
5. Premi **Enter** (oppure **Alt+P**). Il browser apre la pagina dei risultati con il termine già codificato.

> **Suggerimento.** Mentre ti sposti nell'elenco dei servizi, NVDA legge il nome di ciascun servizio. I servizi che non accettano un termine di ricerca nell'URL sono contrassegnati da **"apre la pagina iniziale"**; per questi non è necessario digitare un termine — viene aperta la pagina iniziale del servizio.

> **Nota.** Dopo aver premuto Enter, la finestra di dialogo si chiude e NVDA annuncia quale servizio sta aprendo, per esempio `Apertura della ricerca per Giurisprudenza STF`.

### 5.1 Esempio: ricerca di una tesi giuridica in tre banche dati

1. **NVDA+Shift+P** → digita `dano moral arbitramento` → categoria *Diritto e legislazione* → servizio *Giurisprudenza STF* → **Enter**.
2. Premi di nuovo **NVDA+Shift+P** → il termine è ancora lì? Ridigitalo → categoria *Banche dati scientifiche e archivi* → servizio *SciELO (Articoli scientifici)* → **Enter**.
3. Ripeti l'operazione per *Google Scholar*.

> **Suggerimento.** Se avvii una ricerca con il campo del termine vuoto su un servizio che richiede un termine, il componente aggiuntivo pronuncia `Digita un termine di ricerca prima di cercare.` e non apre nulla.

### 5.2 Servizi senza ricerca diretta

10 dei 55 servizi non accettano un termine di ricerca nell'URL: sono elencati come **"apre la pagina iniziale"** e aprono direttamente la pagina del servizio (il campo del termine non è obbligatorio):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Rilevatore IA), Writer Rilevatore IA, Ahrefs AI Humanizer, OCR Da immagine a testo, Grafiati (Riferimenti ABNT)

## 6. Categorie e servizi (55 servizi)

### IA accademica (10 servizi)

Perplexity AI, Consensus AI, SciSpace (Argomenti), SciSpace (Parafrasi), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Banche dati scientifiche e archivi (18 servizi)

Google Scholar, SciELO (Articoli scientifici), SciELO (Articoli di revisione), SciELO Libri, Portale dei periodici CAPES, Biblioteca digitale brasiliana (BDTD), Riviste USP, Periodici UniCesumar, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Diritto e legislazione (5 servizi)

Jusbrasil / Jus IA, Giurisprudenza STF, LexML Brasile, Norme federali, JusDh (Diritti umani).

### Statistiche e dati sanitari (9 servizi)

IBGE Generale, Biblioteca IBGE, Portale IPEA, PubMed, JAMA Network, BVS Salute, BVS Economia sanitaria, CDC Wonder / VAERS, Descrittori MeSH.

### Ricerca avanzata e dork (7 servizi)

Google Drive Dork accademico, Google PDF Dork, FilePursuit Ebook, Google Esami accademici, Docero (Archivio PDF), Internet Archive, Project Gutenberg.

### Strumenti di produttività (6 servizi)

ZeroGPT (Rilevatore IA), Writer Rilevatore IA, Ahrefs AI Humanizer, OCR Da immagine a testo, Grafiati (Riferimenti ABNT), Agenzia brasiliana dell'ISBN.

## 7. Configurazione

Non è presente alcun pannello delle impostazioni: il componente aggiuntivo funziona con il catalogo integrato. La scorciatoia globale può essere modificata in **Menu NVDA → Preferenze → Gesti di immissione → Ricerca accademica**. Le categorie e i servizi vengono mostrati nella lingua del tuo NVDA (il catalogo include traduzioni in 17 lingue).

## 8. Privacy

Il componente aggiuntivo **non effettua alcuna richiesta di rete**. Legge il termine digitato, costruisce l'URL del servizio selezionato e lo passa al browser predefinito. Tutto ciò che avviene successivamente riguarda esclusivamente il browser e la pagina del servizio, esattamente come se avessi digitato la ricerca direttamente lì.

## 9. Risoluzione dei problemi

- **"Errore: database dei servizi accademici non disponibile."** — il file del catalogo integrato è mancante o non valido; reinstalla il componente aggiuntivo.
- **"Seleziona un servizio di ricerca valido."** — nessun servizio è selezionato nell'elenco; spostati con i tasti freccia e riprova.
- **"Digita un termine di ricerca prima di cercare."** — il servizio richiede un termine; digitalo oppure scegli un servizio contrassegnato da "apre la pagina iniziale".
- **"Il servizio selezionato ha un URL non valido."** — la voce nel catalogo è danneggiata; reinstalla il componente aggiuntivo.
- **"Impossibile aprire il browser."** — Windows non ha un browser predefinito configurato oppure il browser ha riscontrato un errore; imposta un browser predefinito e riprova.
- **La finestra di dialogo non si apre** — verifica che il componente aggiuntivo sia abilitato e che non vi sia un'altra finestra di dialogo in attesa di essere chiusa.

## 10. Cronologia delle versioni

### 1.0.0

- Versione iniziale con 6 categorie e 55 servizi.
- Finestra di dialogo di ricerca con selezione di termine, categoria e servizio; Enter per avviare la ricerca.
- I servizi senza ricerca diretta tramite URL sono contrassegnati e aprono la pagina iniziale.
- Interfaccia e manuale tradotti in 17 lingue.

## 11. Licenza

GPL v2 — la stessa licenza di NVDA.

## 12. Crediti

- Autore: Melhym Quemel — <mpquemel@gmail.com>
