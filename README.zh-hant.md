# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · 繁體中文 · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

將本機保存的一篇學術論文整理為帶有證據定位的精讀檔案、固定版式的Word 文獻導讀，以及規範命名的主文與附錄PDF。目前版本為**v5.4.4**。

[下載完整Skill](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [新版介紹](RELEASE_NOTES_v5.4.4.md)

## 交付內容

| 文件| 內容 |
|---|---|
| `01.英文原文.md` | 規範化正文、完整Methods、圖表注及段落錨點 |
| `02.论文图片简析.md` | 依據正文與圖註解讀核心證據 |
| `03.摘要.md` | 研究問題、設計、關鍵發現與限制 |
| `04.术语表.md` | 名詞、譯名、本文語境及證據定位 |
| `05.文献轮讲归档.md` | 適合學術組會報告的連續正文 |
| `YYYYMMDD-文献导读-自定义名称.docx` | 從05 排版產生的Word 導讀 |
| 規範命名的主文及全部附錄PDF | 與報告放在同一交付目錄，保留原文內容與來源關係 |

Markdown 文件連續編號01—05。 Word 和原文PDF 使用各自的獨立命名規則。沒有附錄時交付主文PDF；Markdown 主文保留原始格式。文獻總覽在本地工作目錄更新，事實、來源、頁碼和審計記錄保存於 `.paper-workflow/`。

## 安裝與配置

此Skill 需要能夠讀取本機檔案、執行Python 腳本並檢索來源的AI 助理。將下載包中的完整 `paper-workflow/` 放入所用工具的技能目錄，或讓助手直接讀取其中的 `SKILL.md`。保留腳本、參考規範與模板的相對位置。

也可克隆倉庫到指定的技能目錄：

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

使用Python 3.11 或以上版本。編輯 `vault-config.yaml`，填寫本地輸出目錄及 `word_export.custom_name`。配置中的普通相對路徑相對於配置文件，`reference_root` 相對於技能目錄。

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

Word 文獻導讀產生使用內建範本。非PDF 附錄的轉換也需要本機工具：Windows 的Office 檔案使用對應的Word、Excel 或PowerPoint；其他系統使用LibreOffice。 Word 頁面審查需要可用的Office 或LibreOffice 渲染環境。 PDF、Word 等文件必須使用MinerU 精準解析接口，解析失敗後須獲得使用者明確授權才能降級到模型多模態識別。首次使用在瀏覽器登入 [MinerU](https://mineru.net/) 並在 [Token 管理](https://mineru.net/apiManage/token) 建立短期Token（90 天，以官網實際期限為準）。在本機交互終端運行 `python scripts/mineru_api.py configure` 隱藏輸入金鑰；也可將Token 提供給AI，透過 `configure --stdin` 或秘密環境變數 `MINERU_API_KEY` 配合 `configure --from-env` 線上校驗並安全保存。憑證僅透過環境變數或skill 外的安全儲存讀取，使用隱藏輸入。每次運行執行 `python scripts/mineru_api.py check`，結果只顯示在對話中；通過後運行 `python scripts/mineru_api.py extract <文件> --output <输出目录>`。操作及錯誤處理見 [憑證規範](references/mineru-auth.md)。

## 使用

提供助理主文和附錄所在目錄，並要求使用本Skill。例如：

> 使用paper-workflow 分析這篇論文，將結果儲存到配置的本機輸出目錄。

05 與Word 展示層完全移除頁碼、頁碼定位、段落定位、目錄、快速導航和內部跳轉，證據定位保存在.paper-workflow/page-map.json 及隱藏工作層。

每次開始運行 `python scripts/session_summary.py read`，結束運行 `session_summary.py record`，按 [會話記錄](references/session-record.md) 保存去隱私化總結。使用 `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` 自動指派六個欄位並匯出；名稱可指定完整DOCX 檔名，避免個人姓名。

流程依序執行憑證檢查、文件清點、附錄轉換、統一命名、正文攝取、證據分析、五份Markdown 寫作、Word 排版、審計與交付。預設在本機輸出，Obsidian 作為唯讀資料來源。原始資料保留不變，複製後的主文PDF 按哈希核對。

原文命名規則：

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

多份附錄依序使用 `-SI-01.pdf`、`-SI-02.pdf` 等等；非法檔案名稱符號替換為空格，保留題目內容。

## 範本與參考資料庫

內容寫作規則已內建於 [writing-standard.md](references/writing-standard.md)，由 `anti-defensive-writing` 中適用於文獻整理的規則提煉，無需單獨安裝。直接陳述觀點、保留證據對應的限定，並刪除冗餘解釋；01 保留原文，02—05 與Word 依用途執行。

`references/fixed/` 儲存Word 範本、樣式參數及內容分配規範，由腳本自動載入二進位範本。模板採用A4、中文宋體與英文Times New Roman，正文12 pt、1.5 倍行距，保留六個大欄目，欄位內使用完整自然段。

`references/database/` 保存使用過程中累積的五份Markdown 和證據快照。按需檢索，預設1 篇樣本，審計通過後自動保存新檔案，按DOI 或題目去重並保留修訂。公開版本以空庫開始；個人論文、分析檔案及本機配置不隨發布包提供。

## 驗證與回饋

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

自動測試檢查轉換與命名、證據與來源、參考庫快照、Word 內容分配及交付完整性。正式論文仍需執行內容審計和逐頁Word 審查。問題和建議請提交至本倉庫的 [Issues](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues)。

許可證：[MIT](LICENSE)。

## 版本記錄

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

完整索引見 [CHANGELOG.md](CHANGELOG.md)。
