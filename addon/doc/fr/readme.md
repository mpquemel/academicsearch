# Academic Search Explorer — Manuel de l'utilisateur

**Version 1.0.0** · Auteur : **Melhym Quemel** — <mpquemel@gmail.com> · [Page du projet](https://github.com/mpquemel/academicsearch)

## 1. Description

**Academic Search Explorer** (`academicsearch`) est un module complémentaire pour NVDA qui accélère la recherche académique, juridique et scientifique en envoyant directement un terme de recherche vers des services web paramétrés dans votre navigateur par défaut.

Il propose une boîte de dialogue de recherche comprenant **6 catégories** et **55 services** — assistants d'IA, bases de données scientifiques, sources juridiques, données statistiques et de santé, recherche avancée (dorks) et outils de productivité — et ouvre la page de recherche appropriée avec le terme déjà encodé, vous évitant ainsi de le ressaisir.

Avec un seul raccourci, vous pouvez :

- Ouvrir la boîte de dialogue de recherche et choisir une catégorie (par exemple *Droit et législation*).
- Choisir un service (par exemple *Jurisprudence STF* ou *Google Scholar*) et appuyer sur **Enter** — le navigateur ouvre la page de résultats avec votre terme.
- Pour les services qui n'acceptent pas de terme dans l'URL (par exemple *ChatGPT* ou *ZeroGPT*), ouvrir la page d'accueil du service sans que le champ de terme soit requis.

## 2. Configuration requise

- **NVDA 2026.1 ou version ultérieure** (Python 3.13, 64-bit).
- **Windows 10 ou version ultérieure**.
- Un **navigateur web par défaut** défini dans Windows (c'est dans celui-ci que la page du service s'ouvre).
- Une **connexion Internet** pour charger la page dans le navigateur (le module complémentaire lui-même n'effectue aucun appel réseau).

## 3. Installation

1. Téléchargez le paquet `academicSearch-1.0.0.nvda-addon`.
2. Ouvrez directement le fichier, ou allez dans **Menu NVDA → Outils → Boutique de modules complémentaires → Installer à partir d'une source externe** et sélectionnez le fichier téléchargé.
3. Confirmez l'installation et redémarrez NVDA lorsque cela vous est demandé.
4. Appuyez sur **NVDA+Shift+P** pour ouvrir la boîte de dialogue de recherche.

Pour le supprimer ultérieurement : **Menu NVDA → Outils → Boutique de modules complémentaires → Modules complémentaires installés → Academic Search Explorer → Supprimer**.

## 4. Commandes et raccourcis clavier

| Raccourci | Catégorie | Action |
|---|---|---|
| **NVDA+Shift+P** | Recherche académique | Ouvre la boîte de dialogue **Academic Search Explorer**. |

Dans la boîte de dialogue :

| Raccourci | Contrôle |
|---|---|
| **Alt+T** | Champ du terme de recherche |
| **Alt+C** | Liste déroulante des catégories |
| **Alt+S** | Liste des services disponibles |
| **Alt+P** | Bouton Rechercher |
| **Alt+O** | Bouton Fermer |
| **Enter** | Dans le champ du terme, lance la recherche ; dans la liste, un double-clic (Enter) ouvre le service sélectionné |
| **Escape** | Ferme la boîte de dialogue |

Vous pouvez modifier le geste global dans **Menu NVDA → Préférences → Gestes de commande → Recherche académique**.

## 5. Utilisation étape par étape

1. Appuyez sur **NVDA+Shift+P**. La boîte de dialogue s'ouvre avec le focus dans le champ du terme de recherche.
2. Saisissez le terme, par exemple `responsabilidade civil inteligência artificial`.
3. Appuyez sur **Alt+C** et choisissez une catégorie, par exemple *Droit et législation*.
4. Appuyez sur **Alt+S** et déplacez-vous avec les touches fléchées jusqu'au service, par exemple *Jurisprudence STF*.
5. Appuyez sur **Enter** (ou **Alt+P**). Le navigateur ouvre la page de résultats avec le terme déjà encodé.

> **Astuce.** Lorsque vous parcourez la liste des services, NVDA lit le nom de chaque service. Les services qui n'acceptent pas de terme de recherche dans l'URL portent la mention **« ouvre la page d'accueil »** ; pour ceux-ci, il n'est pas nécessaire de saisir un terme — la page d'accueil du service s'ouvre directement.

> **Remarque.** Après avoir appuyé sur Enter, la boîte de dialogue se ferme et NVDA annonce le service en cours d'ouverture, par exemple `Ouverture de la recherche sur Jurisprudence STF`.

### 5.1 Exemple : rechercher une thèse juridique dans trois bases

1. **NVDA+Shift+P** → saisissez `dano moral arbitramento` → catégorie *Droit et législation* → service *Jurisprudence STF* → **Enter**.
2. Appuyez de nouveau sur **NVDA+Shift+P** → le terme est-il déjà présent ? Ressaisissez-le → catégorie *Bases de données scientifiques et dépôts* → service *SciELO (Articles scientifiques)* → **Enter**.
3. Répétez l'opération pour *Google Scholar*.

> **Astuce.** Si vous lancez une recherche avec un champ vide sur un service nécessitant un terme, le module complémentaire annonce `Saisissez un terme de recherche avant de lancer la recherche.` et n'ouvre rien.

### 5.2 Services sans recherche directe

10 des 55 services n'acceptent pas de terme de recherche dans l'URL : ils apparaissent avec la mention **« ouvre la page d'accueil »** et ouvrent directement la page du service (le champ de terme n'est pas requis) :

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Détecteur d'IA), Writer Détecteur d'IA, Ahrefs Humaniseur de texte IA, OCR Image vers texte, Grafiati (Références ABNT)

## 6. Catégories et services (55 services)

### IA académique (10 services)

Perplexity AI, Consensus AI, SciSpace (Sujets), SciSpace (Paraphrase), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bases de données scientifiques et dépôts (18 services)

Google Scholar, SciELO (Articles scientifiques), SciELO (Articles de synthèse), SciELO Livres, Portail de revues CAPES, Bibliothèque numérique brésilienne (BDTD), Revues USP, Revues UniCesumar, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Recherche, OpenAIRE Europe, WorldCat.

### Droit et législation (5 services)

Jusbrasil / Jus IA, Jurisprudence STF, LexML Brésil, Normes fédérales, JusDh (Droits humains).

### Statistiques et données de santé (9 services)

IBGE Général, Bibliothèque IBGE, Portail IPEA, PubMed, JAMA Network, BVS Santé, BVS Économie de la santé, CDC Wonder / VAERS, Descripteurs MeSH.

### Recherche avancée et Dorks (7 services)

Google Drive Dork académique, Google PDF Dork, FilePursuit Ebooks, Google Examens académiques, Docero (Base PDF), Internet Archive, Project Gutenberg.

### Outils de productivité (6 services)

ZeroGPT (Détecteur d'IA), Writer Détecteur d'IA, Ahrefs Humaniseur de texte IA, OCR Image vers texte, Grafiati (Références ABNT), Agence brésilienne de l'ISBN.

## 7. Configuration

Il n'existe pas de panneau de paramètres : le module complémentaire fonctionne avec son catalogue intégré. Le raccourci global peut être modifié dans **Menu NVDA → Préférences → Gestes de commande → Recherche académique**. Les catégories et les services s'affichent dans la langue de votre NVDA (le catalogue est traduit en 17 langues).

## 8. Confidentialité

Le module complémentaire **n'effectue lui-même aucune requête réseau**. Il lit le terme que vous avez saisi, construit l'URL du service sélectionné et la transmet à votre navigateur par défaut. Tout ce qui suit se déroule entre votre navigateur et la page du service, exactement comme si vous aviez saisi la recherche directement sur le site.

## 9. Dépannage

- **« Erreur : base de données des services académiques indisponible. »** — le fichier du catalogue intégré est manquant ou invalide ; réinstallez le module complémentaire.
- **« Sélectionnez un service de recherche valide. »** — aucun service n'est sélectionné dans la liste ; déplacez-vous avec les touches fléchées et réessayez.
- **« Saisissez un terme de recherche avant de lancer la recherche. »** — le service nécessite un terme ; saisissez-le ou choisissez un service portant la mention « ouvre la page d'accueil ».
- **« Le service sélectionné possède une URL invalide. »** — l'entrée du catalogue est endommagée ; réinstallez le module complémentaire.
- **« Impossible d'ouvrir le navigateur. »** — aucun navigateur par défaut n'est configuré dans Windows ou le navigateur a rencontré une erreur ; définissez un navigateur par défaut et réessayez.
- **La boîte de dialogue ne s'ouvre pas** — vérifiez que le module complémentaire est activé et qu'aucune autre boîte de dialogue n'est en attente de fermeture.

## 10. Historique des versions

### 1.0.0

- Version initiale comprenant 6 catégories et 55 services.
- Boîte de dialogue de recherche avec saisie du terme et sélection de la catégorie et du service ; Enter pour lancer la recherche.
- Les services sans recherche directe par URL sont signalés et ouvrent la page d'accueil.
- Interface et manuel traduits en 17 langues.

## 11. Licence

GPL v2 — même licence que NVDA.

## 12. Crédits

- Auteur : Melhym Quemel — <mpquemel@gmail.com>
