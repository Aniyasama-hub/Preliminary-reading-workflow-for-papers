# Paper Workflow

<!-- readme-languages -->
[简体中文](README.md) · [English](README.en.md) · [繁體中文](README.zh-hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · Français · [Español](README.es.md) · [Русский](README.ru.md) · [Português](README.pt-br.md)
<!-- /readme-languages -->

Organiser les journaux locaux individuels en archives de lecture détaillées, avec des localisations factuelles, des résumés formatés au format Word et des fichiers PDF respectant les conventions de nommage standardisées pour le texte principal et les annexes. La version actuelle est la **v5.4.4**.

[Télécharger la compétence complète](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/raw/main/dist/paper-workflow-v5.4.4.zip) · [Présentation de la nouvelle version](RELEASE_NOTES_v5.4.4.md)

## Contenu de livraison

| Fichier | Contenu |
|---|---|
| `01.英文原文.md` | Texte principal normalisé, méthodes complètes, légendes des figures et des tableaux, et ancres de paragraphe |
| `02.论文图片简析.md` Interprétation des éléments de preuve clés à partir du texte et des légendes |
| `03.摘要.md` | Questions de recherche, conception, principaux résultats et limites |
| `04.术语表.md` | Terminologie, traductions, contexte textuel et localisation des preuves |
| `05.文献轮讲归档.md` | Texte continu adapté aux réunions de groupes universitaires |
| `YYYYMMDD-文献导读-自定义名称.docx` | Guide des documents Word générés à partir de la mise en forme 05 |
| Le texte principal et toutes les annexes au format PDF avec des conventions de nommage standardisées | Placés dans le même répertoire de diffusion que le rapport, préservant le contenu original et les liens entre les sources |

Les documents Markdown sont numérotés de 01 à 05. Word et le PDF original utilisent leurs propres conventions de nommage. Le PDF contenant le texte principal est fourni sans annexes ; le texte principal Markdown conserve sa mise en forme d'origine. La vue d'ensemble bibliographique est mise à jour dans le répertoire de travail local, tandis que les faits, les sources, les numéros de page et les journaux d'audit sont enregistrés à l'emplacement indiqué. `.paper-workflow/`.

## Installation et configuration

Cette fonctionnalité requiert un assistant IA capable de lire les fichiers locaux, d'exécuter des scripts Python et d'en récupérer le code source. Le package complet sera disponible au téléchargement. `paper-workflow/` Ajoutez-le au catalogue de compétences des outils que vous utilisez, ou laissez l'assistant le lire directement à partir de là. `SKILL.md`Conservez les positions relatives des scripts, des spécifications de référence et des modèles.

Vous pouvez également cloner le dépôt dans un répertoire de compétences spécifique :

```bash
git clone https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers.git paper-workflow
cd paper-workflow
python -m pip install -r requirements.txt
```

Utilisez Python 3.11 ou une version ultérieure. (Modifier) `vault-config.yaml`Saisissez le répertoire de sortie local et `word_export.custom_name`Dans la configuration, un chemin relatif classique est relatif au fichier de configuration.`reference_root` Comparé au catalogue des compétences.

```yaml
vault_root: "../paper-workflow-debug"
word_export:
  enabled: true
  custom_name: "研究主题"
  timezone: "Asia/Shanghai"
```

La génération de guides pour les documents Word utilise des modèles intégrés. La conversion des annexes non PDF nécessite des outils locaux : les fichiers Windows Office utilisent Word, Excel ou PowerPoint ; les autres systèmes utilisent LibreOffice. La prévisualisation des pages Word requiert un environnement de rendu Office ou LibreOffice fonctionnel. Les fichiers PDF, Word et autres doivent utiliser l’interface d’analyse précise de MinerU ; en cas d’échec de l’analyse, une autorisation explicite de l’utilisateur est requise avant de revenir à la reconnaissance multimodale. Les nouveaux utilisateurs doivent se connecter via un navigateur. [MineurU](https://mineru.net/) Et dans [Gestion des jetons](https://mineru.net/apiManage/token) Créez un jeton temporaire (90 jours, sous réserve de la durée réelle indiquée sur le site web officiel). Exécutez-le sur votre terminal interactif local. `python scripts/mineru_api.py configure` La clé d'entrée peut être masquée ; il est également possible de fournir un jeton à l'IA pour traitement. `configure --stdin` ou des variables d'environnement secrètes `MINERU_API_KEY` Coopérer `configure --from-env` Vérifiez et enregistrez les identifiants en ligne en toute sécurité. Les identifiants sont lus uniquement depuis un stockage sécurisé, en dehors des variables d'environnement ou de la compétence, via une entrée masquée. Exécutez cette opération à chaque lancement. `python scripts/mineru_api.py check`Les résultats ne sont affichés que dans la boîte de dialogue ; exécutez-les après approbation. `python scripts/mineru_api.py extract <文件> --output <输出目录>`Pour le fonctionnement et la gestion des erreurs, veuillez consulter [lien/référence]. [Informations d'identification](references/mineru-auth.md).

## utiliser

Fournissez à l'assistant la table des matières du texte principal et des annexes, et demandez-lui d'utiliser cette compétence. Par exemple :

> Utilisez le module paper-workflow pour analyser ce document et enregistrer les résultats dans le répertoire de sortie local configuré.

05. La numérotation des pages, leur positionnement, le positionnement des paragraphes, la table des matières, la navigation rapide et les sauts internes sont entièrement supprimés de la couche de présentation Word. Le positionnement des preuves est stocké dans le fichier .paper-workflow/page-map.json et masqué dans la couche de travail.

Chaque fois qu'il se met en marche `python scripts/session_summary.py read`Fin de la course `session_summary.py record`,selon [Journal de session](references/session-record.md) Enregistrer le résumé de déconfidentialité. Utiliser `python scripts/export_reading_doc.py <论文目录> --auto-plan --name <分享名称>` Il attribue automatiquement six colonnes et les exporte ; le nom peut spécifier le nom complet du fichier DOCX afin d’éviter les noms personnels.

Le flux de travail exécute séquentiellement les étapes suivantes : vérification des identifiants, inventaire des documents, conversion des annexes, normalisation de la dénomination, extraction du texte principal, analyse des preuves, rédaction de cinq documents Markdown, mise en forme Word, audit et livraison. Par défaut, la sortie est effectuée localement, Obsidian servant de source en lecture seule. Les documents originaux sont conservés sans modification ; le PDF du texte principal copié est vérifié à l’aide de hachages.

Règles de dénomination originales :

```text
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目.pdf
期刊简称 年份 第一作者姓氏 中文关键词 正式英文题目-SI.pdf
```

Plusieurs annexes sont utilisées successivement. `-SI-01.pdf`,`-SI-02.pdf` Etc. ; remplacez les caractères illégaux du nom de fichier par des espaces et conservez le contenu de la question.

## Base de données de modèles et de références

Les règles de rédaction de contenu sont intégrées à [normes d'écriture.md](references/writing-standard.md),Dépendre de `anti-defensive-writing` Cet outil est adapté à l'extraction de règles d'organisation de documents et ne nécessite aucune installation supplémentaire. Il énonce clairement les points de vue, conserve les limites des preuves correspondantes et supprime les explications redondantes ; 01 conserve le texte original, 02-05 s'exécutent avec Word selon l'utilisation prévue.

`references/fixed/` Enregistrez le modèle Word, les paramètres de style et les spécifications de répartition du contenu ; le script chargera automatiquement le modèle binaire. Ce modèle utilise le format A4, la police chinoise SimSun et la police anglaise Times New Roman, avec une taille de texte de 12 points et un interligne de 1,5. Il comporte six sections principales, chacune composée de paragraphes complets.

`references/database/` Enregistrez cinq instantanés Markdown et de preuves accumulés lors de l'utilisation. Effectuez des recherches selon vos besoins, avec un échantillon par défaut. Les nouveaux fichiers sont automatiquement enregistrés après validation, avec déduplication par DOI ou titre et conservation des révisions. La version publique est initialisée avec un dépôt vide ; les documents personnels, les fichiers d'analyse et les configurations de machines locales ne sont pas inclus dans le package de distribution.

## Vérification et commentaires

```bash
python -m unittest discover -s tests -v
python scripts/scan_release.py .
python scripts/validate_archive.py <论文目录>
python scripts/collect_deliverables.py <论文目录> --output <交付目录>
```

Les tests automatisés vérifient la transformation et la dénomination des documents, les preuves et les sources, les instantanés de la bibliothèque de référence, l'allocation du contenu Word et l'intégrité de la diffusion. Les articles scientifiques nécessitent toujours un audit de contenu et une vérification page par page du contenu Word. Veuillez soumettre vos questions et suggestions à ce dépôt. [Problèmes](https://github.com/Aniyasama-hub/Preliminary-reading-workflow-for-papers/issues).

licence:[MIT](LICENSE).

## Historique des versions

- [v5.4.4](RELEASE_NOTES_v5.4.4.md)
- [v5.4.3](RELEASE_NOTES_v5.4.3.md)
- [v5.4.2](RELEASE_NOTES_v5.4.2.md)
- [v5.4.1](RELEASE_NOTES_v5.4.1.md)
- [v5.4.0](RELEASE_NOTES_v5.4.0.md)
- [v5.3.0](RELEASE_NOTES_v5.3.0.md)
- [v5.2.0](RELEASE_NOTES_v5.2.0.md)
- [v5.1.0](RELEASE_NOTES_v5.1.0.md)

Voir l'index complet [CHANGELOG.md](CHANGELOG.md).
