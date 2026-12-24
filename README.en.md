# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · English · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

Paper Workflow v5.4.4 converts a local paper into an evidence-linked reading archive, a fixed-layout Word guide, and consistently named main and supplementary PDFs.

[Download the skill](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [Release notes](RELEASE_NOTES_v5.4.4.md)

## Deliverables

| File | Content |
|---|---|
| 01.英文原文.md | Original text, methods, captions and paragraph anchors |
| 02.论文图片简析.md | Evidence from text and figure captions |
| 03.摘要.md | Research question, design, findings and limitations |
| 04.术语表.md | Terms, translations, context and evidence |
| 05.文献轮讲归档.md | Continuous journal-club narrative |
| YYYYMMDD-文献导读-custom-name.docx | Six-section fixed-template reading guide |
| Main and supplementary PDFs | Consistently named copies in the delivery directory |

The English workflow retains compatible filenames and evidence schema. 05 and Word omit page numbers, page references, paragraph locators, contents and quick navigation. Hidden locations are stored in .paper-workflow/page-map.json.

## Installation and use

Use Python 3.11+ and an AI assistant able to read local files, execute scripts and retrieve sources. Extract the complete skill directory and install dependencies with python -m pip install -r requirements.txt. Configure vault-config.yaml with the local output directory, word_export.custom_name and timezone. Use Office or LibreOffice to convert supplements and review every Word page.

Create a short-lived token in [MinerU Token Management](https://mineru.net/apiManage/token). Run python scripts/mineru_api.py configure using hidden input, or configure from a secret environment variable MINERU_API_KEY. Credentials are stored outside the skill; Windows uses current-user DPAPI. Run python scripts/mineru_api.py check at each workflow start and keep authentication status in conversation.

After upload authorization, run:

```bash
python scripts/mineru_api.py extract paper.pdf --output extracted --model-version vlm --enable-formula --enable-table --language en
python scripts/mineru_api.py resume --batch-id <id> --output extracted
python scripts/mineru_to_origin.py <extracted-directory> --output <paper-directory> --source-file <paper-relative-source>
```

Use resume after upload if polling or downloading is interrupted. Multimodal fallback requires explicit user authorization. Review generated original text and page mapping before analysis. Follow [SKILL.en.md](SKILL.en.md) for English output and [writing-standard.md](references/writing-standard.md) for academic writing. Keep the fixed template's A4 layout, fonts, 12 pt body, 1.5 spacing and six sections. Preserve original files and manual changes. The exporter loads the binary template automatically. Retrieve reference samples on demand (one by default). The reference database starts empty and accumulates audited archives at runtime.

Start every session with `python scripts/session_summary.py read` and finish with `session_summary.py record` following [session-record.md](references/session-record.md). Use `python scripts/export_reading_doc.py <paper-directory> --auto-plan --name <share-name>` to allocate six sections and export. Choose a topic label or complete DOCX filename without personal names.

## Verification

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <paper-directory>
python scripts/collect_deliverables.py <paper-directory> --output <delivery-directory>
```

See [CHANGELOG.md](CHANGELOG.md) for historical releases and [MIT](LICENSE) for the license.
