# 会话记录

读取实际配置后，在开始处理前运行：

```bash
python scripts/session_summary.py read --config <配置文件>
```

每次使用结束后（包括中断或未完成）追加一条简明记录：

```bash
python scripts/session_summary.py record --config <配置文件> --input paper.pdf --input supplement.pdf --output 05.文献轮讲归档.md --output topic.docx --mode MinerU --summary "完成分析与导出，待逐页审阅"
```

重复 --input 和 --output 记录全部原始上传文件和实际产出。仅使用去隐私化的文件名标签，含姓名、身份信息或其他个人信息的文件名改用中性别名。摘要只描述工作内容和后续状态，排除个人隐私、完整路径、凭据、Token 和鉴权结果。模式可选 MinerU、authorized-fallback、native-markdown、mixed、incomplete。

记录保存在 vault_root/temp/session-summary.md。输出根目录须位于技能目录与 Git 仓库之外。使用默认配置时可省略 --config。读取时按需要关注相关历史记录。
