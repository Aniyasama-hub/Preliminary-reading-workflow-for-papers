# 正文摄取

先按 [input-preparation.md](input-preparation.md) 完成附录转换、核对与统一命名；使用处理后的 PDF 作为页码与证据来源。

PDF、DOC/DOCX 等文件按 [mineru-auth.md](mineru-auth.md) 调用 MinerU extract 进行精准解析。在线预检、上传授权及失败处理遵循凭据规范。01 英文原文、事实抽取、证据与 02—05 的全部文本语义分析严格参照 MinerU 导出的 Markdown。原生 Markdown 输入直接使用。记录转换工具和版本，无法恢复的块标记 `needs_review`。

保留标题、作者、单位、Abstract、Keywords、全部正文、完整 Methods 和图表注。将参考文献列表与阅读正文分开；参考文献之后的 Methods 单独保留。基金、数据可用性、作者贡献和通讯标记保存在隐藏事实层。

移除页眉页脚、重复文本和 OCR 噪声；保留公式语义、单位、上下标和实验参数。不确定的化学式、基因名和数值保留原片段并标记复核。

每个原文段落附稳定锚点，例如 `<!-- id:P-R2-014 page:7 figs:Fig.3c,Fig.3d -->`。自动转换使用连续 `P-xxx`；人工补充分节锚点时，Abstract 使用 `P-A-xxx`，正文使用 `P-<section>-<index>`，图注使用 `L-Fxx`，表注使用 `L-Txx`；SI 加 `S-` 前缀。页码使用 PDF 内部页码，起点为 1；无可靠页码写 `null`。

`.paper-workflow/page-map.json` 以段落 ID 为键，每项保存 `source_file`、`pages` 和 `section`。源文件使用论文目录内相对路径；无页码写空数组。

转换中间产物保存到 `.paper-workflow/tmp/`。确认正文、哈希和页码映射完整后，只清理可再生缓存。

使用 python scripts/mineru_api.py extract <文件> --output <目录> --model-version vlm --enable-formula --enable-table --language en。模型可选 pipeline，公式与表格识别默认开启，可分别使用 --no-enable-formula、--no-enable-table 关闭。中断后保留 batch_id，运行 python scripts/mineru_api.py resume --batch-id <id> --output <原输出目录>。

每篇主文运行 python scripts/mineru_to_origin.py <解压目录> --output <论文目录> --source-file <论文目录内源文件相对路径>。脚本依据 Markdown 段落及同目录 content_list.json 或 middle.json 的可靠文本匹配生成 P-xxx 锚点、01 和 page-map.json，清除明确标记的页眉页脚。缺少或无法唯一匹配页码时使用 null 和空数组。复核正文、Methods、图表注、参考文献分界及附录；已有 01 或映射时先审阅再处理。
