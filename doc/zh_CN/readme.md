# Academic Search Explorer — 用户手册

**版本 1.0.0** · 作者：**Melhym Quemel** — <mpquemel@gmail.com> · [项目主页](https://github.com/mpquemel/academicsearch)

## 1. 简介

**Academic Search Explorer**（`academicsearch`）是一款 NVDA 插件，可将搜索词直接发送到默认浏览器中的参数化网络服务，从而加快学术、法律和科学研究检索速度。

它提供一个包含 **6 个分类** 和 **55 项服务** 的搜索对话框——涵盖 AI 助手、科学数据库、法律文献来源、统计与健康数据、高级搜索（dorks）以及效率工具——并直接打开已自动编码搜索词的对应搜索页面，无需重复输入。

只需一个快捷键，您就可以：

- 打开搜索对话框并选择一个分类（例如 *法律与法规*）。
- 选择一项服务（例如 *STF 判例* 或 *Google 学术*）并按 **Enter**——浏览器将打开包含您搜索词的结果页面。
- 对于不支持在 URL 中传递搜索词的服务（例如 *ChatGPT* 或 *ZeroGPT*），无需填写搜索词即可直接打开该服务的主页。

## 2. 系统要求

- **NVDA 2026.1 或更高版本**（Python 3.13，64-bit）。
- **Windows 10 或更高版本**。
- 在 Windows 中设置的 **默认网页浏览器**（服务页面将在其中打开）。
- **互联网连接**，用于在浏览器中加载页面（插件本身不发起任何网络请求）。

## 3. 安装

1. 下载 `academicSearch-1.0.0.nvda-addon` 安装包。
2. 直接打开该文件，或前往 **NVDA 菜单 → 工具 → 插件商店 → 从外部来源安装** 并选择下载的文件。
3. 确认安装提示，并在系统提示时重启 NVDA。
4. 按 **NVDA+Shift+P** 打开搜索对话框。

如需日后移除：**NVDA 菜单 → 工具 → 插件商店 → 已安装的插件 → Academic Search Explorer → 移除**。

## 4. 命令与快捷键

| 快捷键 | 分类 | 功能 |
|---|---|---|
| **NVDA+Shift+P** | 学术搜索 | 打开 **Academic Search Explorer** 对话框。 |

对话框内快捷键：

| 快捷键 | 控件 |
|---|---|
| **Alt+T** | 搜索词输入框 |
| **Alt+C** | 分类下拉列表 |
| **Alt+S** | 可用服务列表 |
| **Alt+P** | 搜索按钮 |
| **Alt+O** | 关闭按钮 |
| **Enter** | 在搜索词输入框中执行搜索；在列表中双击（Enter）打开所选服务 |
| **Escape** | 关闭对话框 |

您可以在 **NVDA 菜单 → 选项 → 按键与手势 → 学术搜索** 中更改全局快捷键。

## 5. 分步使用指南

1. 按 **NVDA+Shift+P**。对话框打开，焦点位于搜索词输入框中。
2. 输入搜索词，例如 `responsabilidade civil inteligência artificial`。
3. 按 **Alt+C** 并选择一个分类，例如 *法律与法规*。
4. 按 **Alt+S** 并使用方向键移动到目标服务，例如 *STF 判例*。
5. 按 **Enter**（或 **Alt+P**）。浏览器将打开已对搜索词进行编码的结果页面。

> **提示。** 在服务列表中移动时，NVDA 会朗读每项服务的名称。不支持在 URL 中传递搜索词的服务会标记为 **“打开主页”**；对于此类服务，您无需输入搜索词——将直接打开服务主页。

> **注意。** 按下 Enter 后，对话框将关闭，NVDA 会播报正在打开的服务，例如 `正在打开 STF 判例 的搜索`。

### 5.1 示例：在三个数据库中检索法律论题

1. **NVDA+Shift+P** → 输入 `dano moral arbitramento` → 分类 *法律与法规* → 服务 *STF 判例* → **Enter**。
2. 再次按 **NVDA+Shift+P** → 搜索词还在吗？重新输入 → 分类 *科学数据库与知识库* → 服务 *SciELO（科学论文）* → **Enter**。
3. 对 *Google 学术* 重复上述步骤。

> **提示。** 如果在需要搜索词的服务上以空搜索词发起检索，插件会提示 `请在搜索前输入搜索词。` 且不会打开任何页面。

### 5.2 不支持直接搜索的服务

55 项服务中有 10 项不支持在 URL 中传递搜索词：它们会显示为 **“打开主页”** 并直接打开服务页面（不要求填写搜索词）：

- Google Gemini、Grok AI、Tutor AI、ChatPDF
- CDC Wonder / VAERS
- ZeroGPT（AI 检测器）、Writer AI 检测器、Ahrefs AI 文本人性化工具、OCR 图片转文字、Grafiati（ABNT 参考文献生成）

## 6. 分类与服务（55 项服务）

### 学术 AI（10 项服务）

Perplexity AI、Consensus AI、SciSpace（主题）、SciSpace（改写）、ChatGPT、Google Gemini、Grok AI、Globe Engineer、Tutor AI、ChatPDF。

### 科学数据库与知识库（18 项服务）

Google 学术、SciELO（科学论文）、SciELO（综述文章）、SciELO 图书、CAPES 期刊门户、巴西数字图书馆（BDTD）、USP 期刊、UniCesumar 期刊、Open Library、Library of Congress、DOAJ、Elsevier、ArXiv、Semantic Scholar、OpenAlex 学术、CORE 研究、OpenAIRE 欧洲、WorldCat。

### 法律与法规（5 项服务）

Jusbrasil / Jus IA、STF 判例、LexML 巴西、联邦法规、JusDh（人权）。

### 统计与健康数据（9 项服务）

IBGE 综合、IBGE 图书馆、IPEA 门户、PubMed、JAMA Network、BVS 健康、BVS 卫生经济学、CDC Wonder / VAERS、MeSH 主题词。

### 高级搜索与 Dorks（7 项服务）

Google Drive 学术 Dork、Google PDF Dork、FilePursuit 电子书、Google 学术考试、Docero（PDF 库）、Internet Archive、Project Gutenberg。

### 效率工具（6 项服务）

ZeroGPT（AI 检测器）、Writer AI 检测器、Ahrefs AI 文本人性化工具、OCR 图片转文字、Grafiati（ABNT 参考文献生成）、巴西 ISBN 机构。

## 7. 配置

本插件没有设置面板，直接通过内置目录运行。全局快捷键可在 **NVDA 菜单 → 选项 → 按键与手势 → 学术搜索** 中更改。分类与服务将按您所用 NVDA 的语言显示（内置目录提供 17 种语言翻译）。

## 8. 隐私

本插件本身 **不发起任何网络请求**。它仅读取您输入的搜索词，构建所选服务的 URL，并将其交给默认浏览器打开。此后的所有交互均在浏览器与服务网页之间进行，与您在浏览器中直接输入搜索词完全一致。

## 9. 故障排除

- **“错误：学术服务数据库不可用。”** — 内置目录文件缺失或无效；请重新安装插件。
- **“请选择有效的搜索服务。”** — 列表中未选中任何服务；请使用方向键选择后重试。
- **“请在搜索前输入搜索词。”** — 该服务需要搜索词；请输入搜索词，或选择标记为“打开主页”的服务。
- **“所选服务的 URL 无效。”** — 目录条目已损坏；请重新安装插件。
- **“无法打开浏览器。”** — Windows 未配置默认浏览器或浏览器启动失败；请设置默认浏览器后重试。
- **对话框无法打开** — 请检查插件是否已启用，并确认当前没有其他待关闭的对话框。

## 10. 版本历史

### 1.0.0

- 首次发布，内置 6 个分类和 55 项服务。
- 提供包含搜索词、分类与服务选择的搜索对话框；按 Enter 即可搜索。
- 不支持直接 URL 搜索的服务带有标记，并直接打开其主页。
- 界面与用户手册已翻译为 17 种语言。

## 11. 许可证

GPL v2 — 与 NVDA 采用相同许可证。

## 12. 致谢

- 作者：Melhym Quemel — <mpquemel@gmail.com>
