# Paper Workflow v5.4.4

支持 MinerU vlm/pipeline、公式、表格及语言参数，保存批次记录并通过 resume 恢复轮询和下载。新增 MinerU Markdown 自动生成 01 与隐藏页码映射的脚本，作者介绍冗余套话纳入告警。完善中英文入口、写作示例、历史版本索引与展示层导航清理规范。

- 每次使用前读取 vault_root/temp/session-summary.md，结束时追加原始文件与产出文件清单、处理模式和简明回顾。记录保存在输出根目录的独立 temp 中，使用去隐私化名称和摘要。
- Word 支持 word_export.custom_name 和 --name，接受主题名称及完整 DOCX 文件名；校验与交付依据导出记录确认文件。presenter 保留为可选旧配置字段。
- --auto-plan 根据段落内容自动生成六栏分配方案 .paper-workflow/word-plan.json，保留 --inspect 和 --plan 供手工调整。模板由脚本加载，默认按需检索 1 篇参考样本。
- 精简中英文入口与参考规范中的重复条款，补充会话记录、自动分配及自定义命名测试，更新 ZIP 与 SHA256SUMS。
