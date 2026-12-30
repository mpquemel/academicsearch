# Academic Search Explorer — Manual do Utilizador

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/academicsearch)

## 1. Descrição

O **Academic Search Explorer** (`academicsearch`) é um extra do NVDA que acelera a pesquisa académica, jurídica e científica ao enviar um termo de pesquisa diretamente para serviços web parametrizados no seu navegador predefinido.

Disponibiliza um diálogo de pesquisa com **6 categorias** e **55 serviços** — assistentes de IA, bases de dados científicas, fontes jurídicas, dados estatísticos e de saúde, pesquisa avançada (dorks) e ferramentas de produtividade — e abre a página de pesquisa adequada com o termo já codificado, para que nunca tenha de o voltar a escrever.

Com um único atalho, pode:

- Abrir o diálogo de pesquisa e escolher uma categoria (por exemplo *Direito e legislação*).
- Escolher um serviço (por exemplo *STF Jurisprudência* ou *Google Académico*) e premir **Enter** — o navegador abre a página de resultados com o seu termo.
- Nos serviços que não aceitam um termo no URL (por exemplo *ChatGPT* ou *ZeroGPT*), abrir a página inicial do serviço sem que o campo do termo seja obrigatório.

## 2. Requisitos

- **NVDA 2026.1 ou posterior** (Python 3.13, 64-bit).
- **Windows 10 ou posterior**.
- Um **navegador web predefinido** configurado no Windows (a página do serviço abre nele).
- **Ligação à Internet** para carregar a página no navegador (o extra em si não efetua quaisquer chamadas de rede).

## 3. Instalação

1. Transfira o pacote `academicSearch-1.0.0.nvda-addon`.
2. Abra o ficheiro diretamente ou aceda a **Menu do NVDA → Ferramentas → Loja de extras → Instalar a partir de uma fonte externa** e selecione o ficheiro transferido.
3. Confirme o pedido de instalação e reinicie o NVDA quando solicitado.
4. Prima **NVDA+Shift+P** para abrir o diálogo de pesquisa.

Para o remover mais tarde: **Menu do NVDA → Ferramentas → Loja de extras → Extras instalados → Academic Search Explorer → Remover**.

## 4. Comandos e Atalhos de Teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+P** | Pesquisa Académica | Abre o diálogo **Academic Search Explorer**. |

Dentro do diálogo:

| Atalho | Controlo |
|---|---|
| **Alt+T** | Campo do termo de pesquisa |
| **Alt+C** | Lista pendente de categorias |
| **Alt+S** | Lista de serviços disponíveis |
| **Alt+P** | Botão Pesquisar |
| **Alt+O** | Botão Fechar |
| **Enter** | No campo do termo, executa a pesquisa; na lista, duplo clique (Enter) abre o serviço selecionado |
| **Escape** | Fecha o diálogo |

Pode alterar o comando global em **Menu do NVDA → Preferências → Definir comandos → Pesquisa Académica**.

## 5. Utilização passo a passo

1. Prima **NVDA+Shift+P**. O diálogo abre com o foco no campo do termo de pesquisa.
2. Escreva o termo, por exemplo `responsabilidade civil inteligência artificial`.
3. Prima **Alt+C** e escolha uma categoria, por exemplo *Direito e legislação*.
4. Prima **Alt+S** e percorra com as teclas de seta até ao serviço, por exemplo *STF Jurisprudência*.
5. Prima **Enter** (ou **Alt+P**). O navegador abre a página de resultados com o termo já codificado.

> **Dica.** Enquanto se desloca na lista de serviços, o NVDA lê o nome de cada serviço. Os serviços que não aceitam um termo de pesquisa no URL surgem assinalados como **"abre a página inicial"**; nesses casos, não precisa de escrever um termo — é aberta a página inicial do serviço.

> **Nota.** Depois de premir Enter, o diálogo fecha-se e o NVDA anuncia qual o serviço que está a ser aberto, por exemplo `A abrir pesquisa para STF Jurisprudência`.

### 5.1 Exemplo: pesquisar uma tese jurídica em três bases

1. **NVDA+Shift+P** → escreva `dano moral arbitramento` → categoria *Direito e legislação* → serviço *STF Jurisprudência* → **Enter**.
2. Prima **NVDA+Shift+P** novamente → o termo ainda lá está? Volte a escrevê-lo → categoria *Bases científicas e repositórios* → serviço *SciELO (Artigos Científicos)* → **Enter**.
3. Repita para o *Google Académico*.

> **Dica.** Se iniciar uma pesquisa com o termo vazio num serviço que exige um termo, o extra anuncia `Escreva um termo de pesquisa antes de pesquisar.` e não abre nada.

### 5.2 Serviços sem pesquisa direta

10 dos 55 serviços não aceitam um termo de pesquisa no URL: surgem listados como **"abre a página inicial"** e abrem diretamente a página do serviço (o campo do termo não é obrigatório):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Detetor de IA), Writer Detetor de IA, Ahrefs Humanizador de IA, OCR Imagem para Texto, Grafiati (Referenciador ABNT)

## 6. Categorias e Serviços (55 serviços)

### Inteligência Artificial Académica (10 serviços)

Perplexity AI, Consensus AI, SciSpace (Tópicos), SciSpace (Paráfrase), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bases de Dados Científicas e Repositórios (18 serviços)

Google Académico, SciELO (Artigos Científicos), SciELO (Artigos de Revisão), SciELO Livros, Portal de Periódicos CAPES, Biblioteca Digital Brasileira (BDTD), Revistas USP, Periódicos UniCesumar, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Direito e Legislação (5 serviços)

Jusbrasil / Jus IA, STF Jurisprudência, LexML Brasil, Normas Federais, JusDh (Direitos Humanos).

### Dados Estatísticos e de Saúde (9 serviços)

IBGE Geral, IBGE Biblioteca, Portal IPEA, PubMed, JAMA Network, BVS Saúde, BVS Economia da Saúde, CDC Wonder / VAERS, Descritores MeSH.

### Pesquisa Avançada e Dorks (7 serviços)

Google Drive Académico Dork, Google PDF Dork, FilePursuit Ebooks, Google Exames Académicos, Docero (Base PDF), Internet Archive, Project Gutenberg.

### Ferramentas de Produtividade (6 serviços)

ZeroGPT (Detetor de IA), Writer Detetor de IA, Ahrefs Humanizador de IA, OCR Imagem para Texto, Grafiati (Referenciador ABNT), Agência Brasileira do ISBN.

## 7. Configuração

Não existe painel de definições: o extra funciona com o catálogo integrado. O atalho global pode ser alterado em **Menu do NVDA → Preferências → Definir comandos → Pesquisa Académica**. As categorias e os serviços são apresentados no idioma do seu NVDA (o catálogo dispõe de traduções em 17 idiomas).

## 8. Privacidade

O extra **não efetua qualquer pedido de rede**. Lê o termo que escreveu, constrói o URL do serviço selecionado e entrega-o ao seu navegador predefinido. O que acontece depois é entre o navegador e a página do serviço, exatamente como se tivesse escrito a pesquisa lá.

## 9. Resolução de problemas

- **"Erro: base de dados de serviços académicos indisponível."** — o ficheiro do catálogo integrado está em falta ou é inválido; reinstale o extra.
- **"Selecione um serviço de pesquisa válido."** — nenhum serviço está selecionado na lista; percorra com as teclas de seta e tente novamente.
- **"Escreva um termo de pesquisa antes de pesquisar."** — o serviço necessita de um termo; escreva-o ou escolha um serviço assinalado com "abre a página inicial".
- **"O serviço selecionado tem um URL inválido."** — a entrada do catálogo está danificada; reinstale o extra.
- **"Não foi possível abrir o navegador."** — o Windows não tem um navegador predefinido configurado ou o navegador falhou; defina um navegador predefinido e tente novamente.
- **O diálogo não abre** — verifique se o extra está ativado e se não existe outro diálogo à espera de ser fechado.

## 10. Histórico de versões

### 1.0.0

- Versão inicial com 6 categorias e 55 serviços.
- Diálogo de pesquisa com termo, categoria e seleção de serviço; Enter para pesquisar.
- Os serviços sem pesquisa direta por URL surgem assinalados e abrem a página inicial.
- Interface e manual traduzidos para 17 idiomas.

## 11. Licença

GPL v2 — a mesma licença do NVDA.

## 12. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
