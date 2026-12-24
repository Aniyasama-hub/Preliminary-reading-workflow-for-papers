# Paper Workflow

<!-- readme-languages -->
简体中文 · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

将本机保存的一篇学术论文整理为带证据定位的精读档案、固定版式的 Word 文献导读，以及规范命名的主文与附录 PDF。当前版本为 **v5.4.4**。

[下载完整 Skill](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [新版介绍](RELEASE_NOTES_v5.4.4.md)

## 交付内容

| 文件 | 内容 |
|---|---|
| `01.英文原文.md` | 规范化正文、完整 Methods、图表注及段落锚点 |
| `02.论文图片简析.md` | 依据正文与图注解读核心证据 |
| `03.摘要.md` | 研究问题、设计、关键发现与局限 |
| `04.术语表.md` | 术语、译名、本文语境及证据定位 |
| `05.文献轮讲归档.md` | 适合学术组会汇报的连续正文 |
| `YYYYMMDD-文献导读-自定义名称.docx` | 从 05 排版生成的 Word 导读 |
| 规范命名的主文及全部附录 PDF | 与报告放在同一交付目录，保留原文内容与来源关系 |

Markdown 文档连续编号 01—05。Word 和原文 PDF 使用各自的独立命名规则。没有附录时交付主文 PDF；Markdown 主文保留原格式。文献总览在本地工作目录更新，事实、来源、页码和审计记录保存于 `.paper-workflow/`。

## 安装与配置

此 Skill 需要能够读取本地文件、执行 Python 脚本并检索来源的 AI 助手。将下载包中的完整 `paper-workflow/` 放入所用工具的技能目录，或让助手直接读取其中的 `SKILL.md`。保留脚本、参考规范与模板的相对位置。

也可克隆仓库到指定的技能目录：

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

使用 Python 3.11 或以上版本。编辑 `vault-config.yaml`，填写本地输出目录及 `word_export.custom_name`。配置中的普通相对路径相对于配置文件，`reference_root` 相对于技能目录。

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

Word 文献导读生成使用内置模板。非 PDF 附录的转换还需要本地工具：Windows 的 Office 文件使用相应的 Word、Excel 或 PowerPoint；其他系统使用 LibreOffice。Word 页面审阅需要可用的 Office 或 LibreOffice 渲染环境。PDF、Word 等文件必须使用 MinerU 精准解析接口，解析失败后须获得用户明确授权才能降级到模型多模态识别。首次使用在浏览器登录 [MinerU](https://mineru.net/) 并在 [Token 管理](https://mineru.net/apiManage/token) 创建短期 Token（90 天，以官网实际期限为准）。在本机交互终端运行 `python scripts/mineru_api.py configure` 隐藏输入密钥；也可将 Token 提供给 AI，通过 `configure --stdin` 或秘密环境变量 `MINERU_API_KEY` 配合 `configure --from-env` 在线校验并安全保存。凭据仅通过环境变量或 skill 外的安全存储读取，使用隐藏输入。每次运行执行 `python scripts/mineru_api.py check`，结果只显示在对话中；通过后运行 `python scripts/mineru_api.py extract <文件> --output <输出目录>`。操作及错误处理见 [凭据规范](references/mineru-auth.md)。

## 使用

向助手提供主文和附录所在目录，并要求使用本 Skill。例如：

> 使用 paper-workflow 分析这篇论文，将结果保存到配置的本地输出目录。

05 与 Word 展示层完全移除页码、页码定位、段落定位、目录、快速导航和内部跳转，证据定位保存在 .paper-workflow/page-map.json 及隐藏工作层。

每次开始运行 `python scripts/session_summary.py read`，结束运行 `session_summary.py record`，按 [会话记录](references/session-record.md) 保存去隐私化总结。使用 `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` 自动分配六栏目并导出；名称可指定完整 DOCX 文件名，避免个人姓名。

流程依次执行凭据检查、文件清点、附录转换、统一命名、正文摄取、证据分析、五份 Markdown 写作、Word 排版、审计与交付。默认在本地输出，Obsidian 作为只读资料来源。原始资料保留不变，复制后的主文 PDF 按哈希核对。

原文命名规则：

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

多份附录依次使用 `-SI-01.pdf`、`-SI-02.pdf` 等；非法文件名字符替换为空格，保留题目内容。

## 模板与参考数据库

内容写作规则已内置于 [writing-standard.md](references/writing-standard.md)，由 `anti-defensive-writing` 中适用于文献整理的规则提炼，无需单独安装。直接陈述观点、保留证据对应的限定，并删除冗余解释；01 保留原文，02—05 与 Word 按用途执行。

`references/fixed/` 保存 Word 模板、样式参数及内容分配规范，由脚本自动加载二进制模板。模板采用 A4、中文宋体与英文 Times New Roman，正文 12 pt、1.5 倍行距，保留六个大栏目，栏目内使用完整自然段。

`references/database/` 保存使用过程中积累的五份 Markdown 和证据快照。按需检索，默认 1 篇样本，审计通过后自动保存新档案，按 DOI 或题目去重并保留修订。公开版本以空库开始；个人论文、分析档案及本机配置不随发布包提供。

## 验证与反馈

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

自动测试检查转换与命名、证据与来源、参考库快照、Word 内容分配及交付完整性。正式论文仍需执行内容审计和逐页 Word 审阅。问题和建议请提交至本仓库的 [Issues](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues)。

许可证：[MIT](LICENSE)。

## 版本记录

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

完整索引见 [CHANGELOG.md](CHANGELOG.md)。
