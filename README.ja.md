# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · 日本語 · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

個々の地方紙を、エビデンスに基づいた場所情報、書式設定されたWord文書の要約、本文と付録に標準化された命名規則を用いたPDFファイルなどを含む詳細な閲覧アーカイブに整理します。現在のバージョンは**v5.4.4**です。

[スキルの全文をダウンロード](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) ・ [新バージョンのご紹介](RELEASE_NOTES_v5.4.4.md)

## 配信内容

ファイル | コンテンツ |
|---|---|
| `01.英文原文.md` | 標準化された本文、完全な方法、図表のキャプション、および段落アンカー |
| `02.论文图片简析.md` テキストとキャプションに基づく重要な証拠の解釈 |
| `03.摘要.md` 研究課題、研究デザイン、主な研究結果および限界 |
| `04.术语表.md` 用語、翻訳、テキストの文脈、および証拠の場所 |
| `05.文献轮讲归档.md` | 学術グループの会合に適した連続テキスト |
| `YYYYMMDD-文献导读-自定义名称.docx` | 05 書式設定から生成された Word 文書のガイド |
| 本文およびすべての付録は、標準化された命名規則に従って PDF 形式で提供されます | レポートと同じ配信ディレクトリに配置され、元のコンテンツとソースの関係が維持されます |

Markdown文書には01から05までの連番が付けられます。Wordと元のPDFはそれぞれ独自の命名規則を使用します。本文PDFには付録は含まれません。Markdown本文は元の書式が保持されます。書誌情報はローカル作業ディレクトリで更新され、事実、出典、ページ番号、監査ログは[場所不明]に保存されます。 `.paper-workflow/`。

## インストールと設定

この機能を実現するには、ローカルファイルの読み込み、Pythonスクリプトの実行、およびソースコードの取得が可能なAIアシスタントが必要です。ダウンロードに含まれる完全なパッケージが利用可能です。 `paper-workflow/` 使用するツールのスキルカタログに追加するか、アシスタントにそこから直接読み取らせてください。 `SKILL.md`スクリプト、参照仕様、およびテンプレートの相対的な位置関係を維持する。

リポジトリを特定のスキルディレクトリにクローンすることもできます。

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Python 3.11以降を使用してください。（編集） `vault-config.yaml`ローカル出力ディレクトリに入り、 `word_export.custom_name`設定において、通常の相対パスは設定ファイルからの相対パスです。`reference_root` スキルカタログと比較した場合。

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

Word文書のガイド生成には、組み込みテンプレートが使用されます。PDF以外の付録の変換には、ローカルツールが必要です。Windows Officeファイルの場合は、対応するWord、Excel、またはPowerPointを使用し、その他のシステムの場合はLibreOfficeを使用します。Wordページの閲覧には、使用可能なOfficeまたはLibreOfficeのレンダリング環境が必要です。PDF、Word、およびその他のファイルは、MinerUの高精度解析インターフェースを使用する必要があります。解析が失敗した場合は、モデルマルチモーダル認識にダウングレードする前に、明示的なユーザー認証が必要です。初回ユーザーは、ブラウザ経由でログインする必要があります。 [マイナーU](https://mineru.net/) そして [トークン管理](https://mineru.net/apiManage/token) 短期トークン（90日間、実際の有効期限は公式サイトを参照）を作成します。ローカルの対話型端末で実行してください。 `python scripts/mineru_api.py configure` 入力キーは非表示にすることもできます。あるいは、処理のためにトークンをAIに提供することもできます。 `configure --stdin` または秘密の環境変数 `MINERU_API_KEY` 協力する `configure --from-env` 認証情報をオンラインで検証し、安全に保存します。認証情報は、環境変数やスキルとは別の安全なストレージから、隠し入力を使用してのみ読み取られます。実行ごとに実行されます。 `python scripts/mineru_api.py check`結果はダイアログボックスにのみ表示されます。承認後に実行してください。 `python scripts/mineru_api.py extract <文件> --output <输出目录>`操作方法およびエラー処理については、[リンク/参考資料]を参照してください。 [資格](references/mineru-auth.md)。

## 使用

アシスタントに本文と付録の目次を提供し、このスキルを活用するよう依頼してください。例：

> paper-workflowを使用してこの論文を分析し、結果を設定済みのローカル出力ディレクトリに保存してください。

05. ページ番号、ページ番号の位置、段落の位置、目次、クイックナビゲーション、内部ジャンプは、Wordの表示レイヤーから完全に削除されます。証拠となる位置情報は、.paper-workflow/page-map.jsonに保存され、作業レイヤーで非表示になります。

毎回実行を開始すると `python scripts/session_summary.py read`ランニング終了 `session_summary.py record`、によると [セッションログ](references/session-record.md) プライバシー設定の概要を保存します。 `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` 自動的に6つの列を割り当ててエクスポートします。ファイル名には、個人名を避けるため、DOCXファイルの完全な名前を指定できます。

ワークフローは、認証情報の確認、文書のインベントリ作成、付録の変換、標準化された命名規則の適用、本文の抽出、証拠分析、5つのMarkdown文書の作成、Word形式の書式設定、監査、および配信という手順を順次実行します。出力はデフォルトでローカルで行われ、Obsidianは読み取り専用のソースとして機能します。元の文書は変更されずに保持され、コピーされた本文PDFはハッシュ値を使用して検証されます。

元の命名規則：

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

複数の付録が順次使用される。 `-SI-01.pdf`、`-SI-02.pdf` その他。不正なファイル名文字をスペースに置き換え、質問内容は保持する。

## テンプレートと参照データベース

コンテンツライティングのルールは、 [ライティング標準.md](references/writing-standard.md)、による `anti-defensive-writing` このツールは文書整理のためのルール抽出に適しており、別途インストールする必要はありません。視点を直接的に示し、証拠の限界を保持し、冗長な説明を削除します。01は元のテキストを保持し、02～05は用途に応じてWordで実行します。

`references/fixed/` Wordテンプレート、スタイルパラメータ、およびコンテンツ割り当て仕様を保存すると、スクリプトが自動的にバイナリテンプレートを読み込みます。このテンプレートはA4サイズ、中国語SimSunフォント、英語Times New Romanフォントを使用し、本文は12pt、1.5行間隔で、6つの主要セクションを保持し、各セクション内で完全な段落を使用します。

`references/database/` 使用中に蓄積されたMarkdownファイルと証拠のスナップショットを5つ保存します。必要に応じて検索でき、デフォルトでは1つのサンプルが利用可能です。新しいファイルは監査承認後に自動的に保存され、DOIまたはタイトルで重複が排除され、改訂履歴が保持されます。公開バージョンは空のリポジトリから始まります。個人の論文、分析ファイル、ローカルマシンの構成はリリースパッケージに含まれません。

## 検証とフィードバック

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

自動テストでは、変換と命名規則、証拠と出典、参照ライブラリのスナップショット、Wordコンテンツの割り当て、配信の整合性がチェックされます。正式な論文については、コンテンツの監査とページごとのWordレビューが引き続き必要です。ご質問やご提案は、このリポジトリまでお寄せください。 [問題](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues)。

ライセンス：[MIT](LICENSE)。

## バージョン履歴

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

完全な索引を見る [変更履歴.md](CHANGELOG.md)。
