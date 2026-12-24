# MinerU 凭据与调用

## 首次配置

每次启动 skill，先运行 `python <技能目录>/scripts/mineru_api.py check`。检查结果仅在当前对话中呈现。

缺少凭据、密钥无效、过期或已撤销时，在对话中引导用户：

1. 用浏览器访问 [MinerU 官网](https://mineru.net/)，自行注册并登录。
2. 打开 [API Token 管理](https://mineru.net/apiManage/token)，申请或创建短期 Token。选择 90 天有效期；可选期限和到期时间以官网实际显示为准。已有密钥泄露时先在此撤销旧密钥，再创建新密钥。
3. 在本机交互终端运行 `python <技能目录>/scripts/mineru_api.py configure`，在隐藏输入框粘贴完整 Token，不加 `Bearer`。官网显示到期时间时，按带时区的 ISO 8601 格式填写；未显示则留空。
4. 配置脚本在线检查通过后，再回到对话继续。用户可将 Token 提供给 AI，由 AI 通过 `configure --stdin` 或秘密环境变量 `MINERU_API_KEY` 配合 `configure --from-env` 安全配置并在线校验；也可使用上述本机交互方式。Token 仅通过隐藏输入、标准输入或秘密环境变量传递，持久化使用 skill 外的安全存储。登录验证码由用户在本机输入。

Windows 凭据保存到 `%LOCALAPPDATA%/paper-workflow/mineru.dpapi`，使用当前 Windows 用户的 DPAPI 加密。其他系统保存到 `~/.config/paper-workflow/mineru.json`，文件权限设为 600。凭据文件位于 skill 和论文目录之外，交付和打包范围限于公开规范、脚本、模板及空参考库。托管环境可通过秘密管理功能注入 `MINERU_API_KEY`，可选注入 `MINERU_TOKEN_EXPIRES_AT`；命令示例使用占位符。

## 有效性检查

每次启动均重新在线核验，不沿用上次成功结果。所有带 Token 的请求通过 `mineru_api.Client.request()` 发起：每次请求前检查已知到期时间，每次响应检查鉴权与业务状态。配置后重新运行的任务同样检查。

到期时间取官网填写时间与 JWT 中 `exp` 的较早值。JWT 解码只用于过期预检，不代表签名或权限已验证。Token 不含可读到期时间时，在线检查并在对话中说明到期日未知，不用“配置日期加 90 天”推定实际有效期。

在线预检使用官方 `POST https://mineru.net/api/v4/file-urls/batch`，请求头为 `Authorization: Bearer <运行时读取的 Token>` 和 `Content-Type: application/json`；正文由脚本固定生成：

```json
{"files":[{"name":"auth-check.pdf","data_id":"paper-workflow-auth-check"}],"model_version":"vlm"}
```

该请求仅申请临时上传地址；地址按官方规则过期。仅在 HTTP 200、整数 `code: 0`，且返回非空 `data.batch_id` 与 `data.file_urls` 时，显示“鉴权与上传入口检查通过；实际解析以任务响应为准”。仅显示脱敏状态与错误信息。依照上述完整响应条件判定可用性。

同时识别响应的 `code` 与 `msgCode`：`A0211` 表示过期；`A0202` 或 HTTP 401 表示鉴权失败；HTTP 429、`-60018`、`-60019` 表示限流或额度不足。超时、网络异常、HTTP 5xx、重定向、非 JSON 或其他异常均不能判为有效。停止远程解析，在对话中说明对应状态；修复后重跑检查，不自动反复创建预检任务。

## 文件解析

PDF、DOC/DOCX 等文件使用 MinerU 精准解析。鉴权失败、限流、网络异常、任务失败等均须向用户返回 JSON 状态、错误码及官网提示（如有），引导重新生成有效 Token，或询问用户是否明确授权模型多模态识别；降级识别以用户明确授权为前提。

预检并确认上传授权后，运行 `python <技能目录>/scripts/mineru_api.py extract <文件1> <文件2> --output <论文目录>/.paper-workflow/mineru/`，每批最多 50 个文件。脚本申请上传地址、PUT 上传、轮询结果并下载解压 ZIP，返回 Markdown 与中间产物路径。以导出的 Markdown 为后续语义分析依据。失败 JSON 包含 error_code 及可用的 http_status、code、msgCode、api_message；签名 URL 与 Token 必须脱敏。

上传与下载使用返回的 HTTPS 签名地址，签名传输独立于 Token 鉴权，签名查询参数仅在运行时使用。解析请求中的 Token 只发往 `https://mineru.net/api/v4/`，遇到重定向时终止请求。任务运行中遇到过期或鉴权失败，停止调用，引导更新凭据后恢复任务，使用既有 batch_id 恢复轮询及下载。

远程上传遵循用户对论文上传的授权。转换结果、工具名称和页码映射写入隐藏工作层；凭据、有效期检查结果和鉴权响应只留在对话中。

接口与错误码依据 [MinerU 官方 API 文档](https://mineru.net/apiManage/docs)。

使用 --model-version vlm（默认）或 pipeline，--enable-formula、--enable-table 默认开启，--language en 指定英语。申请批次后脚本输出 batch_id 并在输出目录保存文件对应记录。已完成上传的批次在超时、网络中断或凭据更新后使用 python scripts/mineru_api.py resume --batch-id <id> --output <原输出目录> 恢复；恢复请求只轮询及下载，仍待上传的文件需核实任务状态。
