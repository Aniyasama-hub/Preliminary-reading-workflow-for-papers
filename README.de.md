# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · Deutsch · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

Organisieren Sie gespeicherte wissenschaftliche Arbeiten in einem detaillierten Lesearchiv mit Quellenangaben, einem Word-Dokument mit festem Format und einer PDF-Datei mit standardisierter Benennung für Haupttext und Anhänge. Die aktuelle Version ist **v5.4.4**.

[Laden Sie die vollständige Fertigkeit herunter](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [Einführung der neuen Version](RELEASE_NOTES_v5.4.4.md)

## Lieferinhalte

| Datei | Inhalt |
|---|---|
| `01.英文原文.md` | Standardisierter Haupttext, vollständige Methoden, Bild- und Tabellenunterschriften sowie Absatzanker |
| `02.论文图片简析.md` Interpretation wichtiger Belege anhand von Text und Bildunterschriften |
| `03.摘要.md` | Forschungsfragen, Studiendesign, wichtigste Ergebnisse und Einschränkungen |
| `04.术语表.md` | Terminologie, Übersetzungen, Textkontext und Fundort der Belege |
| `05.文献轮讲归档.md` | Kontinuierlicher Text, geeignet für akademische Gruppenbesprechungen |
| `YYYYMMDD-文献导读-自定义名称.docx` | Ein Leitfaden für Word-Dokumente, die aus der Formatierung 05 generiert wurden |
| Der Haupttext und alle Anhänge im PDF-Format mit standardisierten Namenskonventionen | Im selben Lieferverzeichnis wie der Bericht abgelegt, wodurch der ursprüngliche Inhalt und die Quellenbeziehungen erhalten bleiben |

Markdown-Dokumente werden fortlaufend von 01 bis 05 nummeriert. Word und das ursprüngliche PDF verwenden jeweils eigene Namenskonventionen. Das PDF mit dem Haupttext wird ohne Anhänge ausgeliefert; der Markdown-Haupttext behält seine ursprüngliche Formatierung. Die bibliografische Übersicht wird im lokalen Arbeitsverzeichnis aktualisiert, während Fakten, Quellen, Seitenzahlen und Prüfprotokolle in [Speicherort fehlt] gespeichert werden. `.paper-workflow/`Die

## Installation und Konfiguration

Diese Funktion erfordert einen KI-Assistenten, der lokale Dateien lesen, Python-Skripte ausführen und deren Quellcode abrufen kann. Das vollständige Paket ist im Download enthalten. `paper-workflow/` Fügen Sie es dem Kompetenzkatalog der von Ihnen verwendeten Tools hinzu oder lassen Sie den Assistenten es direkt von dort lesen. `SKILL.md`Die relative Position von Skripten, Referenzspezifikationen und Vorlagen soll beibehalten werden.

Sie können das Repository auch in ein bestimmtes Skill-Verzeichnis klonen:

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Verwenden Sie Python 3.11 oder höher. (Bearbeiten) `vault-config.yaml`Geben Sie das lokale Ausgabeverzeichnis ein und `word_export.custom_name`In der Konfiguration ist ein regulärer relativer Pfad relativ zur Konfigurationsdatei.`reference_root` Im Vergleich zum Kompetenzkatalog.

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

Die Word-Dokumentgenerierung verwendet integrierte Vorlagen. Für die Konvertierung von Nicht-PDF-Anhängen sind lokale Tools erforderlich: Windows Office-Dateien verwenden das entsprechende Word-, Excel- oder PowerPoint-Programm; andere Systeme verwenden LibreOffice. Die Word-Seitenprüfung erfordert eine geeignete Office- oder LibreOffice-Umgebung. PDF-, Word- und andere Dateien müssen die präzise MinerU-Parsing-Schnittstelle verwenden; schlägt das Parsen fehl, ist eine explizite Benutzerautorisierung erforderlich, bevor auf die multimodale Modellerkennung umgeschaltet werden kann. Erstanwender müssen sich über den Browser anmelden. [MinerU](https://mineru.net/) Und in [Token-Verwaltung](https://mineru.net/apiManage/token) Erstellen Sie einen Kurzzeit-Token (90 Tage, die tatsächliche Laufzeit kann je nach Website variieren). Führen Sie ihn auf Ihrem lokalen interaktiven Terminal aus. `python scripts/mineru_api.py configure` Der Eingabeschlüssel kann ausgeblendet werden; alternativ kann der KI ein Token zur Verarbeitung bereitgestellt werden. `configure --stdin` oder geheime Umgebungsvariablen `MINERU_API_KEY` Zusammenarbeiten `configure --from-env` Anmeldeinformationen online überprüfen und sicher speichern. Die Anmeldeinformationen werden ausschließlich aus einem sicheren Speicher außerhalb von Umgebungsvariablen oder der Skill-Funktionalität mittels versteckter Eingabe gelesen. Bei jedem Start ausführen. `python scripts/mineru_api.py check`Die Ergebnisse werden nur im Dialogfeld angezeigt; bitte erst nach Genehmigung ausführen. `python scripts/mineru_api.py extract <文件> --output <输出目录>`Informationen zur Bedienung und Fehlerbehandlung finden Sie unter [Link/Referenz]. [Anmeldeinformationen](references/mineru-auth.md)Die

## verwenden

Stellen Sie dem Assistenten das Inhaltsverzeichnis für den Haupttext und die Anhänge zur Verfügung und bitten Sie ihn, diese Fähigkeit anzuwenden. Zum Beispiel:

> Verwenden Sie paper-workflow, um dieses Dokument zu analysieren und die Ergebnisse im konfigurierten lokalen Ausgabeverzeichnis zu speichern.

05. Seitenzahlen, Seitenzahlenpositionierung, Absatzpositionierung, Inhaltsverzeichnis, Schnellnavigation und interne Sprünge werden vollständig aus der Word-Präsentationsebene entfernt. Die Positionierung der Belege wird in der Datei .paper-workflow/page-map.json gespeichert und in der Arbeitsebene ausgeblendet.

Jedes Mal, wenn es anfängt zu laufen `python scripts/session_summary.py read`Ende des Laufs `session_summary.py record`,entsprechend [Sitzungsprotokoll](references/session-record.md) Speichern Sie die Zusammenfassung zur Aufhebung der Datenschutzbestimmungen. Verwenden Sie `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` Es werden automatisch sechs Spalten zugewiesen und exportiert; der Name kann den vollständigen DOCX-Dateinamen angeben, um persönliche Namen zu vermeiden.

Der Workflow führt die folgenden Schritte nacheinander aus: Überprüfung der Zugangsdaten, Dokumenteninventarisierung, Konvertierung der Anhänge, Standardisierung der Benennung, Extraktion des Haupttextes, Beweisanalyse, Erstellung von fünf Markdown-Dokumenten, Word-Formatierung, Prüfung und Zustellung. Die Ausgabe erfolgt standardmäßig lokal, wobei Obsidian als schreibgeschützte Quelle dient. Die Originaldokumente bleiben unverändert erhalten; die kopierte PDF-Datei mit dem Haupttext wird anhand von Prüfsummen verifiziert.

Ursprüngliche Namensregeln:

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

Mehrere Anhänge werden nacheinander verwendet. `-SI-01.pdf`,`-SI-02.pdf` Etc.; Ersetzen Sie ungültige Dateinamenzeichen durch Leerzeichen und behalten Sie den Inhalt der Frage bei.

## Vorlagen- und Referenzdatenbank

Die Regeln für das Verfassen von Inhalten sind integriert in [writing-standard.md](references/writing-standard.md)Abhängig von `anti-defensive-writing` Dieses Tool eignet sich zum Extrahieren von Regeln für die Dokumentenorganisation und erfordert keine separate Installation. Es stellt Standpunkte direkt dar, berücksichtigt die jeweiligen Einschränkungen der Beweisführung und entfernt redundante Erklärungen; 01 behält den Originaltext bei, 02–05 werden entsprechend dem Verwendungszweck mit Word ausgeführt.

`references/fixed/` Speichern Sie die Word-Vorlage, die Formatvorlagen und die Inhaltszuordnungsspezifikationen. Das Skript lädt dann automatisch die Binärvorlage. Die Vorlage verwendet das A4-Format, die chinesische Schriftart SimSun und die englische Schriftart Times New Roman. Der Fließtext ist in 12 Punkt und mit 1,5-fachem Zeilenabstand formatiert, in sechs Hauptabschnitte unterteilt und enthält jeweils vollständige Absätze.

`references/database/` Speichern Sie fünf Markdown- und Beleg-Snapshots, die während der Nutzung entstanden sind. Suchen Sie nach Bedarf; standardmäßig wird ein Beispiel angezeigt. Neue Dateien werden nach der Freigabe durch einen Prüfer automatisch gespeichert, wobei Duplikate anhand von DOI oder Titel entfernt und Revisionen beibehalten werden. Die öffentliche Version beginnt mit einem leeren Repository; persönliche Dokumente, Analysedateien und lokale Rechnerkonfigurationen sind nicht im Release-Paket enthalten.

## Verifizierung und Feedback

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

Automatisierte Tests prüfen Transformation und Benennung, Belege und Quellen, Referenzbibliotheks-Snapshots, Word-Inhaltszuordnung und die Integrität der Übermittlung. Formale Arbeiten erfordern weiterhin eine Inhaltsprüfung und eine seitenweise Word-Prüfung. Bitte reichen Sie Fragen und Anregungen in diesem Repository ein. [Probleme](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues)Die

Lizenz:[MIT](LICENSE)Die

## Versionsverlauf

- [Version 5.4.4](RELEASE_NOTES_v5.4.4.md)
- [Version 5.4.3](RELEASE_NOTES_v5.4.3.md)
- [Version 5.4.2](RELEASE_NOTES_v5.4.2.md)
- [Version 5.4.1](RELEASE_NOTES_v5.4.1.md)
- [Version 5.4.0](RELEASE_NOTES_v5.4.0.md)
- [Version 5.3.0](RELEASE_NOTES_v5.3.0.md)
- [Version 5.2.0](RELEASE_NOTES_v5.2.0.md)
- [Version 5.1.0](RELEASE_NOTES_v5.1.0.md)

Den vollständigen Index finden Sie hier. [CHANGELOG.md](CHANGELOG.md)Die
