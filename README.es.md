# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · Español · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

Organice los periódicos locales individuales en archivos de lectura detallados con ubicaciones basadas en evidencia, resúmenes formateados en documentos Word y archivos PDF con convenciones de nomenclatura estandarizadas para el texto principal y los apéndices. La versión actual es **v5.4.4**.

[Descarga la habilidad completa](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [Introducción de la nueva versión](RELEASE_NOTES_v5.4.4.md)

## Contenido de entrega

| Archivo | Contenido |
|---|---|
| `01.英文原文.md` Texto principal estandarizado, métodos completos, leyendas de figuras y tablas, y anclajes de párrafo |
| `02.论文图片简析.md` Interpretación de pruebas clave basadas en texto y subtítulos |
| `03.摘要.md` | Preguntas de investigación, diseño, principales hallazgos y limitaciones |
| `04.术语表.md` | Terminología, traducciones, contexto textual y ubicación de las pruebas |
| `05.文献轮讲归档.md` Texto continuo adecuado para reuniones de grupos académicos |
| `YYYYMMDD-文献导读-自定义名称.docx` | Guía para documentos de Word generados a partir del formato 05 |
| El texto principal y todos los apéndices en formato PDF con convenciones de nomenclatura estandarizadas | Ubicados en el mismo directorio de entrega que el informe, conservando el contenido original y las relaciones de origen |

Los documentos Markdown se numeran secuencialmente del 01 al 05. Word y el PDF original utilizan sus propias convenciones de nomenclatura independientes. El PDF del texto principal se entrega sin apéndices; el texto principal en Markdown conserva su formato original. La vista bibliográfica se actualiza en el directorio de trabajo local, mientras que los datos, las fuentes, los números de página y los registros de auditoría se guardan en [ubicación no especificada]. `.paper-workflow/`.

## Instalación y configuración

Esta función requiere un asistente de IA capaz de leer archivos locales, ejecutar scripts de Python y recuperar su código fuente. El paquete completo incluido en la descarga estará disponible. `paper-workflow/` Añádelo al catálogo de habilidades de las herramientas que utilizas, o deja que el asistente lo lea directamente desde allí. `SKILL.md`Conservar las posiciones relativas de los scripts, las especificaciones de referencia y las plantillas.

También puedes clonar el repositorio en un directorio de habilidades específico:

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Utilice Python 3.11 o posterior. (Editar) `vault-config.yaml`Ingrese el directorio de salida local y `word_export.custom_name`En la configuración, una ruta relativa normal es relativa al archivo de configuración.`reference_root` En comparación con el catálogo de habilidades.

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

La generación de guías de documentos de Word utiliza plantillas integradas. La conversión de apéndices que no son PDF requiere herramientas locales: los archivos de Windows Office utilizan Word, Excel o PowerPoint; otros sistemas utilizan LibreOffice. La revisión de páginas de Word requiere un entorno de renderizado de Office o LibreOffice funcional. Los archivos PDF, Word y otros deben utilizar la interfaz de análisis preciso de MinerU; si el análisis falla, se requiere autorización explícita del usuario antes de pasar al reconocimiento multimodal del modelo. Los usuarios nuevos deben iniciar sesión a través del navegador. [MineroU](https://mineru.net/) Y en [Gestión de tokens](https://mineru.net/apiManage/token) Crea un token a corto plazo (90 días, sujeto al plazo real que aparece en el sitio web oficial). Ejecútalo en tu terminal interactiva local. `python scripts/mineru_api.py configure` La clave de entrada puede ocultarse; alternativamente, se puede proporcionar un token a la IA para su procesamiento. `configure --stdin` o variables de entorno secretas `MINERU_API_KEY` Cooperar `configure --from-env` Verifica y guarda de forma segura las credenciales en línea. Las credenciales solo se leen desde un almacenamiento seguro fuera de las variables de entorno o la habilidad, mediante una entrada oculta. Ejecuta en cada ejecución. `python scripts/mineru_api.py check`Los resultados solo se muestran en el cuadro de diálogo; ejecútelos después de su aprobación. `python scripts/mineru_api.py extract <文件> --output <输出目录>`Para el funcionamiento y la gestión de errores, consulte [link/reference]. [Cartas credenciales](references/mineru-auth.md).

## usar

Proporcione al asistente el índice del texto principal y los apéndices, y pídale que utilice esta habilidad. Por ejemplo:

> Utilice paper-workflow para analizar este documento y guardar los resultados en el directorio de salida local configurado.

05. Los números de página, su posición, la posición de los párrafos, la tabla de contenido, la navegación rápida y los saltos internos se eliminan por completo de la capa de presentación de Word. La posición de la evidencia se almacena en .paper-workflow/page-map.json y se oculta en la capa de trabajo.

Cada vez que empieza a funcionar `python scripts/session_summary.py read`Fin de la carrera `session_summary.py record`,de acuerdo a [Registro de sesión](references/session-record.md) Guarda el resumen de privacidad. Utiliza `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` Asigna automáticamente seis columnas y las exporta; el nombre puede especificar el nombre completo del archivo DOCX para evitar nombres personales.

El flujo de trabajo ejecuta secuencialmente los siguientes pasos: verificación de credenciales, inventario de documentos, conversión de apéndices, nomenclatura estandarizada, extracción del texto principal, análisis de evidencia, redacción de cinco documentos Markdown, formato de Word, auditoría y entrega. La salida se genera localmente por defecto, con Obsidian como fuente de solo lectura. Los documentos originales se conservan sin cambios; el PDF del texto principal copiado se verifica mediante hashes.

Reglas de nomenclatura originales:

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

Se utilizan varios apéndices de forma secuencial. `-SI-01.pdf`,`-SI-02.pdf` Etc.; reemplace los caracteres no válidos del nombre de archivo con espacios y conserve el contenido de la pregunta.

## Plantillas y base de datos de referencia

Las reglas de redacción de contenido están integradas en [writing-standard.md](references/writing-standard.md),Depender de `anti-defensive-writing` Esta herramienta es adecuada para extraer reglas de organización de documentos y no requiere instalación adicional. Expresa directamente los puntos de vista, conserva las limitaciones de evidencia correspondientes y elimina las explicaciones redundantes; 01 conserva el texto original, 02-05 se ejecutan con Word según el uso previsto.

`references/fixed/` Guarda la plantilla de Word, los parámetros de estilo y las especificaciones de asignación de contenido, y el script cargará automáticamente la plantilla binaria. La plantilla utiliza tamaño A4, fuente china SimSun y fuente inglesa Times New Roman, con el texto principal a 12 puntos y un interlineado de 1,5, seis secciones principales y párrafos completos dentro de cada sección.

`references/database/` Guarda cinco instantáneas de Markdown y evidencia acumuladas durante el uso. Realiza búsquedas según sea necesario, con una muestra por defecto. Los archivos nuevos se guardan automáticamente tras la aprobación de la auditoría, eliminando duplicados por DOI o título y conservando las revisiones. La versión pública comienza con un repositorio vacío; los documentos personales, los archivos de análisis y las configuraciones de máquinas locales no se incluyen en el paquete de lanzamiento.

## Verificación y retroalimentación

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

Las pruebas automatizadas verifican la transformación y la nomenclatura, las evidencias y las fuentes, las instantáneas de la biblioteca de referencias, la asignación de contenido de Word y la integridad de la entrega. Los documentos formales aún requieren auditoría de contenido y revisión página por página en Word. Envíe sus preguntas y sugerencias a este repositorio. [Asuntos](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues).

licencia:[MIT](LICENSE).

## Historial de versiones

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

Consulte el índice completo. [REGISTRO DE CAMBIOS.md](CHANGELOG.md).
