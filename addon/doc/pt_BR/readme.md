# Academic Search Explorer — Manual do Usuário

**Versão 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página do projeto](https://github.com/mpquemel/academicsearch)

## 1. Descrição

O **Academic Search Explorer** (`academicsearch`) é um complemento do NVDA que acelera a pesquisa acadêmica, jurídica e científica, enviando um termo de busca direto para serviços web parametrizados no navegador padrão.

Oferece um diálogo de pesquisa com **6 categorias** e **55 serviços** — assistentes de IA, bases científicas, fontes jurídicas, dados estatísticos e de saúde, busca avançada (dorks) e ferramentas de produtividade — e abre a página de busca certa com o termo já codificado, sem precisar digitar de novo.

Com um único atalho você pode:

- Abrir o diálogo de pesquisa e escolher uma categoria (por exemplo *Direito e Legislação*).
- Escolher um serviço (por exemplo *STF Jurisprudência* ou *Google Acadêmico*) e pressionar **Enter** — o navegador abre a página de resultados com o seu termo.
- Nos serviços que não aceitam termo na URL (por exemplo *ChatGPT* ou *ZeroGPT*), abrir a página inicial do serviço sem o campo de termo ser exigido.

## 2. Requisitos

- **NVDA 2026.1 ou superior** (Python 3.13, 64 bits).
- **Windows 10 ou superior**.
- Um **navegador web padrão** definido no Windows (é lá que a página do serviço abre).
- **Conexão com a internet** para carregar a página no navegador (o complemento em si não faz nenhuma chamada de rede).

## 3. Instalação

1. Baixe o pacote `academicSearch-1.0.0.nvda-addon`.
2. Abra o arquivo diretamente ou vá em **Menu NVDA → Ferramentas → Loja de Complementos → Instalar a partir de fonte externa** e selecione o arquivo baixado.
3. Confirme a instalação e reinicie o NVDA quando for solicitado.
4. Pressione **NVDA+Shift+P** para abrir o diálogo de pesquisa.

Para remover depois: **Menu NVDA → Ferramentas → Loja de Complementos → Complementos instalados → Academic Search Explorer → Remover**.

## 4. Comandos e atalhos de teclado

| Atalho | Categoria | Ação |
|---|---|---|
| **NVDA+Shift+P** | Pesquisa Acadêmica | Abre o diálogo **Academic Search Explorer**. |

Dentro do diálogo:

| Atalho | Controle |
|---|---|
| **Alt+T** | Campo do termo de pesquisa |
| **Alt+C** | Lista de categorias |
| **Alt+S** | Lista de serviços disponíveis |
| **Alt+P** | Botão Pesquisar |
| **Alt+O** | Botão Fechar |
| **Enter** | No campo do termo, executa a pesquisa; na lista, duplo clique (Enter) abre o serviço selecionado |
| **Escape** | Fecha o diálogo |

Você pode alterar o gesto global em **Menu NVDA → Preferências → Definir Gestos → Pesquisa Acadêmica**.

## 5. Uso passo a passo

1. Pressione **NVDA+Shift+P**. O diálogo abre com o foco no campo do termo de pesquisa.
2. Digite o termo, por exemplo `responsabilidade civil inteligência artificial`.
3. Pressione **Alt+C** e escolha uma categoria, por exemplo *Direito e Legislação*.
4. Pressione **Alt+S** e ande com as setas até o serviço, por exemplo *STF Jurisprudência*.
5. Pressione **Enter** (ou **Alt+P**). O navegador abre a página de resultados com o termo já codificado.

> **Dica.** Ao percorrer a lista de serviços, o NVDA lê o nome de cada um. Os serviços que não aceitam termo na URL aparecem marcados como **"abre a página inicial"**; nesses, você não precisa digitar termo — a página inicial do serviço é aberta.

> **Nota.** Depois de pressionar Enter, o diálogo fecha e o NVDA anuncia qual serviço está sendo aberto, por exemplo `Direcionando pesquisa para STF Jurisprudência`.

### 5.1 Exemplo: pesquisando uma tese jurídica em três bases

1. **NVDA+Shift+P** → digite `dano moral arbitramento` → categoria *Direito e Legislação* → serviço *STF Jurisprudência* → **Enter**.
2. Pressione **NVDA+Shift+P** de novo → o termo ainda está lá? redigite → categoria *Bases Científicas e Repositórios* → serviço *SciELO (Artigos Científicos)* → **Enter**.
3. Repita para o *Google Acadêmico*.

> **Dica.** Se você iniciar uma pesquisa com o termo vazio em um serviço que precisa de termo, o complemento fala `Digite um termo de pesquisa antes de buscar.` e não abre nada.

### 5.2 Serviços sem busca direta

10 dos 55 serviços não aceitam termo de busca na URL: aparecem como **"abre a página inicial"** e abrem direto a página do serviço (o campo de termo não é exigido):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Detector IA), Writer Detector IA, Ahrefs Humanizar Texto, OCR Imagem para Texto, Grafiati (Referenciador ABNT)

## 6. Categorias e Serviços (55 serviços)

### Inteligência Artificial Acadêmica (10 serviços)

Perplexity AI, Consensus AI, SciSpace (Temas), SciSpace (Paráfrase), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bases Científicas e Repositórios (18 serviços)

Google Acadêmico, SciELO (Artigos Científicos), SciELO (Artigos de Revisão), SciELO Livros, Portal de Periódicos CAPES, Biblioteca Digital Brasileira (BDTD), Revistas USP, UniCesumar Periódicos, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Pesquisas, OpenAIRE Europe, WorldCat.

### Direito e Legislação (5 serviços)

Jusbrasil / Jus IA, STF Jurisprudência, LexML Brasil, Normas Federais, JusDh (Direitos Humanos).

### Dados Estatísticos e Saúde (9 serviços)

IBGE Geral, IBGE Biblioteca, IPEA Portal, PubMed, JAMA Network, BVS Saúde, BVS Economia da Saúde, CDC Wonder / VAERS, Descritores MeSH.

### Busca Avançada e Dorks (7 serviços)

Google Drive Acadêmico (Dork), Google PDF Dork, FilePursuit Ebooks, Google Provas Acadêmicas, Docero (Base PDF), Internet Archive, Projeto Gutenberg.

### Ferramentas de Produtividade (6 serviços)

ZeroGPT (Detector IA), Writer Detector IA, Ahrefs Humanizar Texto, OCR Imagem para Texto, Grafiati (Referenciador ABNT), Agência Brasileira do ISBN.

## 7. Configuração

Não há painel de configurações: o complemento funciona com o catálogo embutido. O atalho global pode ser alterado em **Menu NVDA → Preferências → Definir Gestos → Pesquisa Acadêmica**. As categorias e os serviços aparecem no idioma do seu NVDA.

## 8. Privacidade

O complemento **não faz nenhuma requisição de rede**. Ele lê o termo digitado, monta a URL do serviço escolhido e a entrega ao navegador padrão. O que acontece depois é entre o navegador e a página do serviço, exatamente como se você tivesse digitado a busca lá.

## 9. Solução de problemas

- **"Erro: Banco de dados de serviços acadêmicos indisponível."** — o arquivo do catálogo embutido está ausente ou inválido; reinstale o complemento.
- **"Selecione um serviço de busca válido."** — nenhum serviço está selecionado na lista; ande com as setas e tente de novo.
- **"Digite um termo de pesquisa antes de buscar."** — o serviço precisa de termo; digite-o ou escolha um serviço marcado "abre a página inicial".
- **"O serviço selecionado tem uma URL inválida."** — a entrada do catálogo está danificada; reinstale o complemento.
- **"Não foi possível abrir o navegador."** — o Windows não tem navegador padrão configurado ou o navegador falhou; defina um navegador padrão e tente de novo.
- **O diálogo não abre** — verifique se o complemento está ativado e se não há outro diálogo aguardando para ser fechado.

## 10. Histórico de versões

### 1.0.0

- Versão inicial com 6 categorias e 55 serviços.
- Diálogo de pesquisa com termo, categoria e seleção de serviço; Enter para pesquisar.
- Serviços sem busca direta por URL aparecem marcados e abrem a página inicial.
- Interface e manual traduzidos em 17 idiomas.

## 11. Licença

GPL v2 — mesma licença do NVDA.

## 12. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
