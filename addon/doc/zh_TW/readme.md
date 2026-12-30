# Academic Search Explorer — 使用手冊

**版本 1.0.0** · 作者：**Melhym Quemel** — <mpquemel@gmail.com> · [專案頁面](https://github.com/mpquemel/academicsearch)

## 1. 簡介

**Academic Search Explorer** (`academicsearch`) 是一款 NVDA 附加元件，可將搜尋詞直接傳送至預設瀏覽器中的參數化網頁服務，加速學術、法律與科學研究。

它提供包含 **6 個分類** 與 **55 項服務** 的搜尋對話方塊——涵蓋 AI 助理、科學資料庫、法律資源、統計與健康資料、進階搜尋（dorks）以及生產力工具——並以已編碼的搜尋詞開啟對應的搜尋頁面，讓您無需重複輸入。

只要一個快捷鍵，您就能：

- 開啟搜尋對話方塊並選擇分類（例如 *法律與法規*）。
- 選擇一項服務（例如 *STF 判例* 或 *Google 學術搜尋*）並按下 **Enter** — 瀏覽器隨即開啟包含您搜尋詞的結果頁面。
- 針對不接受在 URL 中帶入搜尋詞的服務（例如 *ChatGPT* 或 *ZeroGPT*），無需填寫搜尋詞欄位即可開啟該服務的首頁。

## 2. 系統需求

- **NVDA 2026.1 或更新版本** (Python 3.13, 64-bit)。
- **Windows 10 或更新版本**。
- 在 Windows 中設定的 **預設網頁瀏覽器**（服務頁面將在此開啟）。
- **網際網路連線**，以便在瀏覽器中載入頁面（此附加元件本身不會發出任何網路要求）。

## 3. 安裝

1. 下載 `academicSearch-1.0.0.nvda-addon` 套件。
2. 直接開啟該檔案，或前往 **NVDA 功能表 → 工具 → 附加元件商店 → 從外部來源安裝**，並選取下載的檔案。
3. 確認安裝提示，並在系統要求時重新啟動 NVDA。
4. 按下 **NVDA+Shift+P** 開啟搜尋對話方塊。

若日後需要移除：**NVDA 功能表 → 工具 → 附加元件商店 → 已安裝的附加元件 → Academic Search Explorer → 移除**。

## 4. 指令與鍵盤快捷鍵

| 快捷鍵 | 分類 | 動作 |
|---|---|---|
| **NVDA+Shift+P** | 學術搜尋 | 開啟 **Academic Search Explorer** 對話方塊。 |

對話方塊內的操作：

| 快捷鍵 | 控制項 |
|---|---|
| **Alt+T** | 搜尋詞欄位 |
| **Alt+C** | 分類下拉式清單 |
| **Alt+S** | 可用服務清單 |
| **Alt+P** | 搜尋按鈕 |
| **Alt+O** | 關閉按鈕 |
| **Enter** | 在搜尋詞欄位中執行搜尋；在清單中連按兩下 (Enter) 開啟所選服務 |
| **Escape** | 關閉對話方塊 |

您可以在 **NVDA 功能表 → 偏好設定 → 輸入手勢 → 學術搜尋** 中變更全域手勢。

## 5. 逐步使用說明

1. 按下 **NVDA+Shift+P**。對話方塊隨即開啟，且焦點位於搜尋詞欄位中。
2. 輸入搜尋詞，例如 `responsabilidade civil inteligência artificial`。
3. 按下 **Alt+C** 並選擇一個分類，例如 *法律與法規*。
4. 按下 **Alt+S** 並使用方向鍵移至目標服務，例如 *STF 判例*。
5. 按下 **Enter**（或 **Alt+P**）。瀏覽器會開啟已編碼搜尋詞的結果頁面。

> **提示。** 當您在服務清單中移動時，NVDA 會朗讀每項服務的名稱。不接受在 URL 中帶入搜尋詞的服務會標示為 **「開啟首頁」**；對於這類服務，您不需要輸入搜尋詞，系統會直接開啟該服務的首頁。

> **備註。** 按下 Enter 後，對話方塊會關閉，且 NVDA 會宣告正在開啟的服務，例如 `正在開啟 STF 判例的搜尋`。

### 5.1 範例：在三個資料庫中搜尋法律論點

1. **NVDA+Shift+P** → 輸入 `dano moral arbitramento` → 分類 *法律與法規* → 服務 *STF 判例* → **Enter**。
2. 再次按下 **NVDA+Shift+P** → 搜尋詞還在嗎？請重新輸入 → 分類 *科學資料庫與典藏庫* → 服務 *SciELO（科學論文）* → **Enter**。
3. 對 *Google 學術搜尋* 重複相同步驟。

> **提示。** 若您在需要搜尋詞的服務中，於搜尋詞為空的情況下啟動搜尋，附加元件會宣告 `搜尋前請先輸入搜尋詞。` 且不會開啟任何頁面。

### 5.2 不支援直接搜尋的服務

55 項服務中有 10 項不接受在 URL 中帶入搜尋詞：它們在清單中會標示為 **「開啟首頁」**，並直接開啟該服務頁面（搜尋詞欄位非必填）：

- Google Gemini、Grok AI、Tutor AI、ChatPDF
- CDC Wonder / VAERS
- ZeroGPT（AI 偵測器）、Writer AI 偵測器、Ahrefs AI 人性化改寫、OCR 圖片轉文字、Grafiati（ABNT 參考文獻產生器）

## 6. 分類與服務（55 項服務）

### 學術 AI（10 項服務）

Perplexity AI、Consensus AI、SciSpace（主題）、SciSpace（改寫）、ChatGPT、Google Gemini、Grok AI、Globe Engineer、Tutor AI、ChatPDF。

### 科學資料庫與典藏庫（18 項服務）

Google 學術搜尋、SciELO（科學論文）、SciELO（綜述論文）、SciELO 圖書、CAPES 期刊入口網站、巴西數位學位論文庫 (BDTD)、USP 期刊、UniCesumar 期刊、Open Library、Library of Congress、DOAJ、Elsevier、ArXiv、Semantic Scholar、OpenAlex Academic、CORE 研究、OpenAIRE Europe、WorldCat。

### 法律與法規（5 項服務）

Jusbrasil / Jus IA、STF 判例、LexML 巴西、聯邦法規標準、JusDh（人權）。

### 統計與健康資料（9 項服務）

IBGE 綜合資料、IBGE 圖書館、IPEA 入口網站、PubMed、JAMA Network、BVS 健康資訊網、BVS 健康經濟學、CDC Wonder / VAERS、MeSH 主題詞。

### 進階搜尋與 Dorks（7 項服務）

Google 雲端硬碟學術 Dork、Google PDF Dork、FilePursuit 電子書、Google 學術考試題庫、Docero（PDF 資料庫）、Internet Archive、Project Gutenberg。

### 生產力工具（6 項服務）

ZeroGPT（AI 偵測器）、Writer AI 偵測器、Ahrefs AI 人性化改寫、OCR 圖片轉文字、Grafiati（ABNT 參考文獻產生器）、巴西 ISBN 機構。

## 7. 設定

本附加元件沒有設定面板：它直接使用內建目錄運作。全域快捷鍵可在 **NVDA 功能表 → 偏好設定 → 輸入手勢 → 學術搜尋** 中變更。分類與服務會以您 NVDA 的語言顯示（目錄提供 17 種語言的翻譯）。

## 8. 隱私權

本附加元件本身 **不會發出任何網路要求**。它只會讀取您輸入的搜尋詞，組合出所選服務的 URL，並將其交給預設瀏覽器。之後的所有操作皆在瀏覽器與服務頁面之間進行，與您直接在該頁面輸入搜尋詞完全相同。

## 9. 疑難排解

- **「錯誤：無法使用學術服務資料庫。」** — 內建目錄檔案遺失或無效；請重新安裝附加元件。
- **「請選擇有效的搜尋服務。」** — 清單中尚未選取任何服務；請使用方向鍵選取後再試一次。
- **「搜尋前請先輸入搜尋詞。」** — 此服務需要搜尋詞；請輸入搜尋詞，或選擇標示為「開啟首頁」的服務。
- **「所選服務的 URL 無效。」** — 目錄項目已損毀；請重新安裝附加元件。
- **「無法開啟瀏覽器。」** — Windows 未設定預設瀏覽器或瀏覽器啟動失敗；請設定預設瀏覽器後再試一次。
- **對話方塊無法開啟** — 請確認附加元件已啟用，且沒有其他對話方塊正等待關閉。

## 10. 版本歷程

### 1.0.0

- 初始版本，包含 6 個分類與 55 項服務。
- 提供搜尋對話方塊，支援輸入搜尋詞、選擇分類與服務；按 Enter 執行搜尋。
- 不支援直接 URL 搜尋的服務會加以標示並開啟首頁。
- 介面與使用手冊翻譯為 17 種語言。

## 11. 授權條款

GPL v2 — 與 NVDA 相同的授權條款。

## 12. 致謝

- 作者：Melhym Quemel — <mpquemel@gmail.com>
