# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · 한국어 · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

개별 지역 신문을 상세한 읽기 자료 보관소로 정리하세요. 자료에는 근거 기반 위치 정보, 서식이 지정된 Word 문서 요약, 그리고 본문과 부록에 표준화된 명명 규칙을 적용한 PDF 파일이 포함됩니다. 현재 버전은 **v5.4.4**입니다.

[전체 스킬을 다운로드하세요](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [새 버전 소개](RELEASE_NOTES_v5.4.4.md)

## 콘텐츠 배송

| 파일 | 콘텐츠 |
|---|---|
| `01.英文原文.md` 표준화된 본문, 완벽한 방법론, 그림 및 표 설명, 그리고 단락 기준선 포함 |
| `02.论文图片简析.md` 텍스트와 캡션을 기반으로 핵심 증거 해석하기 |
| `03.摘要.md` 연구 질문, 설계, 주요 결과 및 한계점 |
| `04.术语表.md` 용어, 번역, 문맥 및 증거 위치 |
| `05.文献轮讲归档.md` | 학술 그룹 회의에 적합한 연속 텍스트 |
| `YYYYMMDD-文献导读-自定义名称.docx` | 05가지 서식 지정을 통해 생성된 Word 문서에 대한 가이드 |
본문 및 모든 부록은 표준화된 명명 규칙을 준수하는 PDF 형식으로 제공됩니다. 보고서와 동일한 배송 디렉토리에 배치되어 원본 콘텐츠 및 출처 관계를 유지합니다.

마크다운 문서는 01부터 05까지 순차적으로 번호가 매겨집니다. Word 파일과 원본 PDF 파일은 각각 독립적인 명명 규칙을 사용합니다. 본문 PDF 파일은 부록 없이 제공되며, 마크다운 본문은 원본 서식을 유지합니다. 참고문헌 개요는 로컬 작업 디렉터리에서 업데이트되며, 사실 정보, 출처, 페이지 번호 및 감사 로그는 [위치 정보 누락]에 저장됩니다. `.paper-workflow/`.

## 설치 및 구성

이 기능을 구현하려면 로컬 파일을 읽고, 파이썬 스크립트를 실행하고, 소스 코드를 가져올 수 있는 AI 도우미가 필요합니다. 다운로드에 포함된 전체 패키지를 이용하실 수 있습니다. `paper-workflow/` 사용하는 도구의 스킬 카탈로그에 추가하거나, 어시스턴트가 거기에서 직접 읽도록 하세요. `SKILL.md`스크립트, 참조 사양 및 템플릿의 상대적 위치를 유지합니다.

저장소를 지정된 스킬 디렉터리에 복제할 수도 있습니다.

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Python 3.11 이상 버전을 사용하세요. (수정) `vault-config.yaml`로컬 출력 디렉터리로 이동하십시오. `word_export.custom_name`설정에서 일반적인 상대 경로는 설정 파일을 기준으로 합니다.`reference_root` 스킬 목록과 비교했을 때.

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

Word 문서 가이드 생성에는 내장 템플릿이 사용됩니다. PDF 이외의 부록을 변환하려면 로컬 도구가 필요합니다. Windows Office 파일의 경우 해당 Word, Excel 또는 PowerPoint를 사용하고, 다른 시스템에서는 LibreOffice를 사용합니다. Word 페이지 검토에는 사용 가능한 Office 또는 LibreOffice 렌더링 환경이 필요합니다. PDF, Word 및 기타 파일은 MinerU의 정확한 구문 분석 인터페이스를 사용해야 합니다. 구문 분석에 실패할 경우, 다중 모달 인식 모델로 다운그레이드하기 전에 명시적인 사용자 승인이 필요합니다. 처음 사용하는 사용자는 브라우저를 통해 로그인해야 합니다. [마이너U](https://mineru.net/) 그리고 안에 [토큰 관리](https://mineru.net/apiManage/token) 단기 토큰(90일, 실제 유효기간은 공식 웹사이트 참조)을 생성하세요. 로컬 대화형 터미널에서 해당 토큰을 실행하세요. `python scripts/mineru_api.py configure` 입력 키를 숨길 수도 있고, 또는 AI가 처리할 토큰을 제공할 수도 있습니다. `configure --stdin` 또는 비밀 환경 변수 `MINERU_API_KEY` 맞잡다 `configure --from-env` 자격 증명을 온라인에서 확인하고 안전하게 저장합니다. 자격 증명은 환경 변수나 스킬 외부의 보안 저장소에서만 숨겨진 입력을 사용하여 읽어옵니다. 매 실행 시마다 이 작업을 수행합니다. `python scripts/mineru_api.py check`결과는 대화 상자에만 표시됩니다. 승인 후 실행하십시오. `python scripts/mineru_api.py extract <文件> --output <输出目录>`작동 및 오류 처리에 대해서는 [링크/참고 자료]를 참조하십시오. [신임장](references/mineru-auth.md).

## 사용

조교에게 본문과 부록의 목차를 제공하고, 이 기술을 활용해 달라고 요청하세요. 예를 들면 다음과 같습니다.

> paper-workflow를 사용하여 이 논문을 분석하고 결과를 구성된 로컬 출력 디렉터리에 저장하십시오.

05. 페이지 번호, 페이지 번호 위치, 단락 위치, 목차, 빠른 탐색 및 내부 이동 기능이 Word 프레젠테이션 레이어에서 완전히 제거되었습니다. 증거 위치 정보는 .paper-workflow/page-map.json 파일에 저장되며 작업 레이어에서는 숨겨져 있습니다.

매번 실행을 시작할 때마다 `python scripts/session_summary.py read`실행 종료 `session_summary.py record`,에 따르면 [세션 로그](references/session-record.md) 개인정보 보호 해제 요약을 저장하세요. 사용 `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` 자동으로 6개의 열을 지정하고 내보냅니다. 파일 이름에는 개인 이름이 포함되지 않도록 전체 DOCX 파일 이름을 지정할 수 있습니다.

워크플로는 자격 증명 확인, 문서 목록 작성, 부록 변환, 표준화된 이름 지정, 본문 추출, 증거 분석, 5개의 마크다운 문서 작성, 워드 서식 지정, 감사 및 전달의 다음 단계를 순차적으로 실행합니다. 출력은 기본적으로 로컬에서 수행되며, Obsidian은 읽기 전용 소스로 사용됩니다. 원본 문서는 변경되지 않고 유지되며, 복사된 본문 PDF는 해시를 사용하여 검증됩니다.

원래 명명 규칙:

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

여러 부록이 순차적으로 사용됩니다. `-SI-01.pdf`,`-SI-02.pdf` 기타; 파일 이름에 허용되지 않는 문자를 공백으로 바꾸고 질문 내용은 그대로 유지합니다.

## 템플릿 및 참조 데이터베이스

콘텐츠 작성 규칙은 기본적으로 포함되어 있습니다. [글쓰기 표준.md](references/writing-standard.md)~에 의존하다 `anti-defensive-writing` 이 도구는 문서 구성 규칙을 추출하는 데 적합하며 별도의 설치가 필요하지 않습니다. 관점을 직접적으로 제시하고, 해당 증거의 한계를 유지하며, 중복되는 설명을 제거합니다. 01은 원문을 그대로 유지하고, 02~05는 사용 목적에 따라 Word에서 실행합니다.

`references/fixed/` Word 템플릿, 스타일 매개변수 및 콘텐츠 할당 사양을 저장하면 스크립트가 자동으로 바이너리 템플릿을 불러옵니다. 이 템플릿은 A4 크기, 중국어 SimSun 글꼴 및 영어 Times New Roman 글꼴을 사용하며, 본문 텍스트는 12pt 크기에 1.5줄 간격으로 설정되어 있고, 6개의 주요 섹션을 유지하며 각 섹션 내에 완전한 단락을 사용합니다.

`references/database/` 사용 중에 축적된 Markdown 및 증거 스냅샷 5개를 저장합니다. 필요에 따라 검색할 수 있으며, 기본적으로 하나의 샘플이 표시됩니다. 새 파일은 감사 승인 후 자동으로 저장되며, DOI 또는 제목으로 중복을 제거하고 수정 내역을 유지합니다. 공개 버전은 빈 저장소로 시작하며, 개인 논문, 분석 파일 및 로컬 컴퓨터 구성은 릴리스 패키지에 포함되지 않습니다.

## 검증 및 피드백

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

자동화된 테스트는 변환 및 명명, 증거 및 출처, 참조 라이브러리 스냅샷, Word 콘텐츠 할당 및 전달 무결성을 확인합니다. 공식 문서의 경우 여전히 콘텐츠 감사 및 페이지별 Word 검토가 필요합니다. 질문이나 제안 사항은 이 저장소에 제출해 주십시오. [문제점](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues).

특허:[MIT](LICENSE).

## 버전 기록

- [버전 5.4.4](RELEASE_NOTES_v5.4.4.md)
- [버전 5.4.3](RELEASE_NOTES_v5.4.3.md)
- [버전 5.4.2](RELEASE_NOTES_v5.4.2.md)
- [버전 5.4.1](RELEASE_NOTES_v5.4.1.md)
- [버전 5.4.0](RELEASE_NOTES_v5.4.0.md)
- [버전 5.3.0](RELEASE_NOTES_v5.3.0.md)
- [버전 5.2.0](RELEASE_NOTES_v5.2.0.md)
- [버전 5.1.0](RELEASE_NOTES_v5.1.0.md)

전체 목록을 보려면 여기를 클릭하세요. [변경로그.md](CHANGELOG.md).
