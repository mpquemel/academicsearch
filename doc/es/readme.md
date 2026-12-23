# Academic Search Explorer — Manual de usuario

**Versión 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página del proyecto](https://github.com/mpquemel/academicsearch)

## 1. Descripción

**Academic Search Explorer** (`academicsearch`) es un complemento de NVDA que agiliza la investigación académica, jurídica y científica al enviar un término de búsqueda directamente a servicios web parametrizados en tu navegador predeterminado.

Ofrece un diálogo de búsqueda con **6 categorías** y **55 servicios** — asistentes de IA, bases de datos científicas, fuentes jurídicas, datos estadísticos y de salud, búsqueda avanzada (dorks) y herramientas de productividad — y abre la página de búsqueda adecuada con el término ya codificado, para que no tengas que volver a escribirlo.

Con un solo atajo puedes:

- Abrir el diálogo de búsqueda y elegir una categoría (por ejemplo *Derecho y legislación*).
- Elegir un servicio (por ejemplo *STF Jurisprudencia* o *Google Académico*) y pulsar **Enter** — el navegador abre la página de resultados con tu término.
- En los servicios que no aceptan un término en la URL (por ejemplo *ChatGPT* o *ZeroGPT*), abrir la página principal del servicio sin que el campo de término sea obligatorio.

## 2. Requisitos

- **NVDA 2026.1 o posterior** (Python 3.13, 64-bit).
- **Windows 10 o posterior**.
- Un **navegador web predeterminado** configurado en Windows (la página del servicio se abre allí).
- **Conexión a Internet** para cargar la página en el navegador (el complemento en sí no realiza ninguna llamada de red).

## 3. Instalación

1. Descarga el paquete `academicSearch-1.0.0.nvda-addon`.
2. Abre el archivo directamente o ve a **Menú NVDA → Herramientas → Tienda de complementos → Instalar desde una fuente externa** y selecciona el archivo descargado.
3. Confirma el aviso de instalación y reinicia NVDA cuando se te solicite.
4. Pulsa **NVDA+Shift+P** para abrir el diálogo de búsqueda.

Para eliminarlo más adelante: **Menú NVDA → Herramientas → Tienda de complementos → Complementos instalados → Academic Search Explorer → Eliminar**.

## 4. Comandos y atajos de teclado

| Atajo | Categoría | Acción |
|---|---|---|
| **NVDA+Shift+P** | Búsqueda Académica | Abre el diálogo **Academic Search Explorer**. |

Dentro del diálogo:

| Atajo | Control |
|---|---|
| **Alt+T** | Campo del término de búsqueda |
| **Alt+C** | Lista desplegable de categorías |
| **Alt+S** | Lista de servicios disponibles |
| **Alt+P** | Botón Buscar |
| **Alt+O** | Botón Cerrar |
| **Enter** | En el campo de término, ejecuta la búsqueda; en la lista, doble clic (Enter) abre el servicio seleccionado |
| **Escape** | Cierra el diálogo |

Puedes cambiar el gesto global en **Menú NVDA → Preferencias → Gestos de entrada → Búsqueda Académica**.

## 5. Uso paso a paso

1. Pulsa **NVDA+Shift+P**. El diálogo se abre con el foco en el campo del término de búsqueda.
2. Escribe el término, por ejemplo `responsabilidade civil inteligência artificial`.
3. Pulsa **Alt+C** y elige una categoría, por ejemplo *Derecho y legislación*.
4. Pulsa **Alt+S** y desplázate con las teclas de flecha hasta el servicio, por ejemplo *STF Jurisprudencia*.
5. Pulsa **Enter** (o **Alt+P**). El navegador abre la página de resultados con el término ya codificado.

> **Consejo.** Mientras te desplazas por la lista de servicios, NVDA lee el nombre de cada servicio. Los servicios que no aceptan un término de búsqueda en la URL aparecen marcados como **"abre página principal"**; para esos servicios no necesitas escribir un término — se abre la página principal del servicio.

> **Nota.** Después de pulsar Enter, el diálogo se cierra y NVDA anuncia qué servicio se está abriendo, por ejemplo `Abriendo búsqueda para STF Jurisprudencia`.

### 5.1 Ejemplo: buscar una tesis jurídica en tres bases

1. **NVDA+Shift+P** → escribe `dano moral arbitramento` → categoría *Derecho y legislación* → servicio *STF Jurisprudencia* → **Enter**.
2. Pulsa **NVDA+Shift+P** de nuevo → ¿el término sigue ahí? Vuelve a escribirlo → categoría *Bases científicas y repositorios* → servicio *SciELO (Artículos científicos)* → **Enter**.
3. Repite para *Google Académico*.

> **Consejo.** Si inicias una búsqueda con el término vacío en un servicio que necesita un término, el complemento dice `Escribe un término de búsqueda antes de buscar.` y no abre nada.

### 5.2 Servicios sin búsqueda directa

10 de los 55 servicios no aceptan un término de búsqueda en la URL: aparecen listados como **"abre página principal"** y abren directamente la página del servicio (el campo de término no es obligatorio):

- Google Gemini, Grok AI, Tutor AI, ChatPDF
- CDC Wonder / VAERS
- ZeroGPT (Detector de IA), Writer AI Detector, Ahrefs AI Humanizer, OCR Imagen a Texto, Grafiati (Referenciador ABNT)

## 6. Categorías y servicios (55 servicios)

### Inteligencia artificial académica (10 servicios)

Perplexity AI, Consensus AI, SciSpace (Temas), SciSpace (Paráfrasis), ChatGPT, Google Gemini, Grok AI, Globe Engineer, Tutor AI, ChatPDF.

### Bases científicas y repositorios (18 servicios)

Google Académico, SciELO (Artículos científicos), SciELO (Artículos de revisión), SciELO Libros, Portal de Periódicos CAPES, Biblioteca Digital Brasileña (BDTD), Revistas USP, Revistas UniCesumar, Open Library, Library of Congress, DOAJ, Elsevier, ArXiv, Semantic Scholar, OpenAlex Academic, CORE Research, OpenAIRE Europe, WorldCat.

### Derecho y legislación (5 servicios)

Jusbrasil / Jus IA, STF Jurisprudencia, LexML Brasil, Normas Federales, JusDh (Derechos Humanos).

### Datos estadísticos y de salud (9 servicios)

IBGE General, Biblioteca IBGE, Portal IPEA, PubMed, JAMA Network, BVS Salud, BVS Economía de la Salud, CDC Wonder / VAERS, Descriptores MeSH.

### Búsqueda avanzada y dorks (7 servicios)

Google Drive Académico Dork, Google PDF Dork, FilePursuit Ebooks, Google Exámenes Académicos, Docero (Base PDF), Internet Archive, Project Gutenberg.

### Herramientas de productividad (6 servicios)

ZeroGPT (Detector de IA), Writer AI Detector, Ahrefs AI Humanizer, OCR Imagen a Texto, Grafiati (Referenciador ABNT), Agencia Brasileña del ISBN.

## 7. Configuración

No hay panel de configuración: el complemento funciona con el catálogo integrado. El atajo global puede cambiarse en **Menú NVDA → Preferencias → Gestos de entrada → Búsqueda Académica**. Las categorías y los servicios se muestran en el idioma de tu NVDA (el catálogo tiene traducciones en 17 idiomas).

## 8. Privacidad

El complemento **no realiza ninguna solicitud de red por sí mismo**. Lee el término que escribiste, construye la URL del servicio seleccionado y la entrega a tu navegador predeterminado. Lo que ocurre después queda entre el navegador y la página del servicio, exactamente igual que si hubieras escrito la búsqueda allí.

## 9. Solución de problemas

- **"Error: base de datos de servicios académicos no disponible."** — falta el archivo del catálogo integrado o no es válido; reinstala el complemento.
- **"Selecciona un servicio de búsqueda válido."** — no hay ningún servicio seleccionado en la lista; desplázate con las teclas de flecha e inténtalo de nuevo.
- **"Escribe un término de búsqueda antes de buscar."** — el servicio necesita un término; escríbelo o elige un servicio marcado como "abre página principal".
- **"El servicio seleccionado tiene una URL no válida."** — la entrada del catálogo está dañada; reinstala el complemento.
- **"No se pudo abrir el navegador."** — Windows no tiene un navegador predeterminado configurado o el navegador falló; configura un navegador predeterminado e inténtalo de nuevo.
- **El diálogo no se abre** — comprueba que el complemento esté activado y que no haya otro diálogo esperando a cerrarse.

## 10. Historial de versiones

### 1.0.0

- Versión inicial con 6 categorías y 55 servicios.
- Diálogo de búsqueda con selección de término, categoría y servicio; Enter para buscar.
- Los servicios sin búsqueda directa por URL aparecen marcados y abren la página principal.
- Interfaz y manual traducidos a 17 idiomas.

## 11. Licencia

GPL v2 — misma licencia que NVDA.

## 12. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
