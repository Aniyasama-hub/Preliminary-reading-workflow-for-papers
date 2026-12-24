# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Русский](README.ru.md) · Português
<!-- /readme-languages -->

Organize jornais locais individuais em arquivos de leitura detalhados com localizações baseadas em evidências, resumos formatados em documentos do Word e PDFs com convenções de nomenclatura padronizadas para o texto principal e apêndices. A versão atual é **v5.4.4**.

[Baixe a Skill completa](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [Introdução à nova versão](RELEASE_NOTES_v5.4.4.md)

## Conteúdo da entrega

| Arquivo | Conteúdo |
|---|---|
| `01.英文原文.md` | Texto principal padronizado, métodos completos, legendas de figuras e tabelas e âncoras de parágrafo |
| `02.论文图片简析.md` Interpretação de Evidências Chave com Base em Texto e Legendas |
| `03.摘要.md` Questões de pesquisa, delineamento, principais resultados e limitações |
| `04.术语表.md` | Terminologia, traduções, contexto textual e localização de evidências |
| `05.文献轮讲归档.md` | Texto contínuo adequado para reuniões de grupos acadêmicos |
| `YYYYMMDD-文献导读-自定义名称.docx` | Um guia para documentos do Word gerados a partir da formatação 05 |
| O texto principal e todos os apêndices em formato PDF com convenções de nomenclatura padronizadas | Inseridos no mesmo diretório de entrega do relatório, preservando o conteúdo original e as relações entre as fontes |

Os documentos Markdown são numerados sequencialmente de 01 a 05. O Word e o PDF original utilizam convenções de nomenclatura independentes. O PDF com o texto principal é entregue sem apêndices; o texto principal em Markdown mantém sua formatação original. A visão geral bibliográfica é atualizada no diretório de trabalho local, enquanto fatos, fontes, números de página e registros de auditoria são salvos em [local ausente]. `.paper-workflow/`.

## Instalação e configuração

Essa habilidade requer um assistente de IA capaz de ler arquivos locais, executar scripts Python e recuperar seu código-fonte. O pacote completo estará disponível para download. `paper-workflow/` Adicione-a ao catálogo de habilidades das ferramentas que você usa ou deixe o assistente lê-la diretamente de lá. `SKILL.md`Preserve as posições relativas de scripts, especificações de referência e modelos.

Você também pode clonar o repositório para um diretório de habilidades específico:

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Use Python 3.11 ou posterior. (Editar) `vault-config.yaml`Insira o diretório de saída local e `word_export.custom_name`Na configuração, um caminho relativo regular é relativo ao arquivo de configuração.`reference_root` Em comparação com o catálogo de habilidades.

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

A geração de guias em documentos do Word utiliza modelos integrados. A conversão de anexos que não sejam PDFs requer ferramentas locais: arquivos do Office para Windows utilizam o Word, Excel ou PowerPoint correspondentes; outros sistemas utilizam o LibreOffice. A revisão de páginas do Word requer um ambiente de renderização do Office ou LibreOffice funcional. Arquivos PDF, Word e outros devem utilizar a interface de análise sintática precisa do MinerU; caso a análise falhe, é necessária a autorização explícita do usuário antes de recorrer ao reconhecimento multimodal do modelo. Usuários que acessam o sistema pela primeira vez devem fazer login através do navegador. [MinerU](https://mineru.net/) E em [Gerenciamento de Tokens](https://mineru.net/apiManage/token) Crie um token de curto prazo (90 dias, sujeito ao prazo real no site oficial). Execute-o em seu terminal interativo local. `python scripts/mineru_api.py configure` A chave de entrada pode ser ocultada; alternativamente, um token pode ser fornecido à IA para processamento. `configure --stdin` ou variáveis ​​de ambiente secretas `MINERU_API_KEY` Cooperar `configure --from-env` Verifique e salve credenciais online com segurança. As credenciais são lidas apenas de um armazenamento seguro fora das variáveis ​​de ambiente ou da skill, usando entrada oculta. Execute a cada execução. `python scripts/mineru_api.py check`Os resultados são exibidos apenas na caixa de diálogo; execute após a aprovação. `python scripts/mineru_api.py extract <文件> --output <输出目录>`Para informações sobre operação e tratamento de erros, consulte [link/referência]. [Credenciais](references/mineru-auth.md).

## usar

Forneça ao assistente o sumário do texto principal e dos apêndices e solicite que ele utilize essa habilidade. Por exemplo:

> Utilize o paper-workflow para analisar este documento e salve os resultados no diretório de saída local configurado.

05. A numeração de páginas, o posicionamento dos números de página, o posicionamento dos parágrafos, o sumário, a navegação rápida e os saltos internos foram completamente removidos da camada de apresentação do Word. O posicionamento das evidências é armazenado em .paper-workflow/page-map.json e oculto na camada de trabalho.

Cada vez que ele começa a funcionar `python scripts/session_summary.py read`Fim da corrida `session_summary.py record`,de acordo com [Registro da sessão](references/session-record.md) Salve o resumo de desprivacidade. Use `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` Atribui automaticamente seis colunas e as exporta; o nome pode especificar o nome completo do arquivo DOCX para evitar nomes pessoais.

O fluxo de trabalho executa sequencialmente as seguintes etapas: verificação de credenciais, inventário de documentos, conversão de apêndices, padronização da nomenclatura, extração do texto principal, análise de evidências, criação de cinco documentos Markdown, formatação em Word, auditoria e entrega. A saída é realizada localmente por padrão, com o Obsidian servindo como fonte somente leitura. Os documentos originais são mantidos inalterados; o PDF com o texto principal copiado é verificado por meio de hashes.

Regras de nomenclatura originais:

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

Vários apêndices são usados ​​sequencialmente. `-SI-01.pdf`,`-SI-02.pdf` Etc.; substitua caracteres inválidos no nome do arquivo por espaços e mantenha o conteúdo da pergunta.

## Modelos e Banco de Dados de Referência

As regras de redação de conteúdo estão incorporadas em [padrão-de-escrita.md](references/writing-standard.md)Depende de `anti-defensive-writing` Esta ferramenta é adequada para extrair regras de organização de documentos e não requer instalação separada. Ela apresenta os pontos de vista diretamente, mantém as limitações de evidência correspondentes e remove explicações redundantes; 01 mantém o texto original, 02-05 executam com o Word de acordo com o uso pretendido.

`references/fixed/` Salve o modelo do Word, os parâmetros de estilo e as especificações de alocação de conteúdo, e o script carregará automaticamente o modelo binário. O modelo utiliza o formato A4, a fonte chinesa SimSun e a fonte inglesa Times New Roman, com o texto principal em tamanho 12 e espaçamento entre linhas de 1,5, mantendo seis seções principais e utilizando parágrafos completos em cada seção.

`references/database/` Salve cinco instantâneos de Markdown e evidências acumulados durante o uso. Pesquise conforme necessário, com uma amostra por padrão. Novos arquivos são salvos automaticamente após a aprovação da auditoria, eliminando duplicatas por DOI ou título e mantendo as revisões. A versão pública começa com um repositório vazio; documentos pessoais, arquivos de análise e configurações de máquina local não estão incluídos no pacote de distribuição.

## Verificação e Feedback

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

Os testes automatizados verificam a transformação e a nomenclatura, as evidências e as fontes, os instantâneos da biblioteca de referência, a alocação de conteúdo do Word e a integridade da entrega. Artigos formais ainda exigem auditoria de conteúdo e revisão página por página do Word. Envie suas perguntas e sugestões para este repositório. [Problemas](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues).

licença:[MIT](LICENSE).

## Histórico de versões

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

Veja o índice completo [CHANGELOG.md](CHANGELOG.md).
