# Word 文献导读

从 `05.文献轮讲归档.md` 取内容，使用固定模板生成 Word。沿用 [writing-standard.md](writing-standard.md) 的表达与证据强度，措辞修订先在 05 完成。

在配置中设置 `word_export.custom_name` 和 `word_export.timezone`，或通过 `--name` 指定分享名称，命令行优先。引导用户使用主题名称，避免个人姓名。普通名称生成 `YYYYMMDD-文献导读-<自定义名称>.docx`，以 .docx 结尾的名称原样使用。旧配置 presenter 为可选兼容字段。

05 的展示层遵循 [deliverables.md](deliverables.md)。导出脚本自动加载固定模板，AI 读取内容分配规范即可。

默认运行 `python <技能目录>/scripts/export_reading_doc.py <论文目录> --auto-plan --name <自定义名称>`，自动按内容关键词生成六栏目分配方案及 Word。核对分配结果。需要手工调整时运行同一脚本的 `--inspect`，取得正文段落 ID 和源文件 SHA-256，修订分配方案后使用 `--plan <方案路径>`。按语义把完整段落分配到模板的六个栏目，写入 `.paper-workflow/word-plan.json`。保留栏目内源段落顺序，每段恰好使用一次。归档缺少某个栏目的内容时，先在归档中依据已核验证据补全，不在 Word 阶段编造。

方案使用以下 JSON 结构；各数组填 `--inspect` 返回的实际 ID，不照抄示例编号：

```json
{
  "source_sha256": "<当前源文件 SHA-256>",
  "sections": {
    "scientific_question": ["P0001"],
    "design": ["P0002"],
    "innovation": ["P0003"],
    "evidence": ["P0004"],
    "reflection": ["P0005"],
    "authors": ["P0006"]
  }
}
```

运行 `python <技能目录>/scripts/export_reading_doc.py <论文目录>`，生成自定义命名的 DOCX 和隐藏的 `word-export.json`。已有同名 Word 时先比较内容，保留人工修订；只有明确需要替换自动生成文件时使用 `--overwrite`。

用可用的 Word 或 LibreOffice 导出 PDF，转成逐页预览并检查所有页面。保持原始模板、字体和字号，调整孤立标题、截断、重叠、异常空页与分页；渲染结果和日志只放在隐藏工作目录。检查通过后在 `word-export.json` 写入 `checks.visual_audit: pass`、`renderer` 和 `reviewed_pages`。无法渲染时记录 `needs_review` 并告知用户，视觉通过以逐页审阅为依据。

逐页检查时同时确认正文、页眉、页脚、脚注与尾注没有页码；不插入 PAGE、NUMPAGES、SECTIONPAGES、PAGEREF、TOC 域、目录控件、内部跳转或返回顶部链接。导出脚本拒绝含这些内容的来源或模板，档案校验与交付再次检查。

最后运行档案校验并完成模型审计。修改正文时先改 Markdown，再重新分配和生成。
