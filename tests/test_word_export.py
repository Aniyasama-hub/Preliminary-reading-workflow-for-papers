from pathlib import Path
from tempfile import TemporaryDirectory
import sys,unittest,zipfile,copy,json,subprocess
from xml.etree import ElementTree as E

SKILL=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(SKILL/'scripts'))
from export_reading_doc import build,inspect_source,SECTION_KEYS,W,auto_plan
from test_workflow import make_archive,write_json
from validate_archive import validate

class WordExportTests(unittest.TestCase):
    def setUp(self):
        local=Path(__file__).resolve().parent/'test-runs';local.mkdir(exist_ok=True)
        self.temp=TemporaryDirectory(dir=local);self.root=Path(self.temp.name)
        self.source=self.root/'05.文献轮讲归档.md'
        self.source.write_text('# 中文题目\n\n'+ '\n\n'.join(f'完整段落{i}，讨论实验问题与证据。[E001]' for i in range(6)),encoding='utf-8')
        snapshot=inspect_source(self.source)
        self.plan={'source_sha256':snapshot['source_sha256'],'sections':{key:[f'P{i+1:04d}'] for i,key in enumerate(SECTION_KEYS)}}
        self.meta={'title':'中文题目','paperTitle':'English title'}
        self.config={'custom_name':'研究主题','timezone':'Asia/Shanghai'}
    def tearDown(self):self.temp.cleanup()
    def export(self):return build(self.source,self.plan,self.meta,self.config,self.root,date='20261030')
    def test_complete_content_and_reference_styles(self):
        result=self.export()
        with zipfile.ZipFile(result['path']) as z,zipfile.ZipFile(SKILL/'references/fixed/reading-template.docx') as baseline:
            self.assertEqual(z.read('word/styles.xml'),baseline.read('word/styles.xml'))
            self.assertEqual(z.read('word/theme/theme1.xml'),baseline.read('word/theme/theme1.xml'))
            tree=E.fromstring(z.read('word/document.xml'));original=E.fromstring(baseline.read('word/document.xml'))
            self.assertEqual(E.tostring(tree.find('.//'+W+'sectPr')),E.tostring(original.find('.//'+W+'sectPr')))
            content=''.join(t.text or '' for t in tree.iter(W+'t'))
            for i in range(6):self.assertEqual(content.count(f'完整段落{i}'),1)
            self.assertNotIn('[E001]',content);self.assertNotIn('{{',content)
        self.assertEqual(result['checks']['visual_audit'],'pending')
    def test_missing_or_repeated_paragraph_is_rejected(self):
        self.plan['sections']['authors']=['P0001']
        with self.assertRaisesRegex(ValueError,'不遗漏'):self.export()
        self.assertFalse(list(self.root.glob('*.docx')))
    def test_changed_source_requires_new_plan(self):
        with self.source.open('a',encoding='utf-8') as s:s.write('\n\n新增段落。')
        with self.assertRaisesRegex(ValueError,'哈希'):self.export()
    def test_existing_word_is_preserved(self):
        result=self.export();path=Path(result['path']);original=path.read_bytes()
        with self.assertRaisesRegex(ValueError,'已存在'):self.export()
        self.assertEqual(path.read_bytes(),original)
    def test_author_identifiers_block_export(self):
        with self.source.open('a',encoding='utf-8') as s:s.write(' Email a@example.org')
        self.plan['source_sha256']=inspect_source(self.source)['source_sha256']
        with self.assertRaisesRegex(ValueError,'身份编号'):self.export()
    def test_author_doi_and_project_url_allowed(self):
        with self.source.open('a', encoding='utf-8') as stream:
            stream.write(' Paper title 10.1234/example https://example.org/project')
        self.plan['source_sha256'] = inspect_source(self.source)['source_sha256']
        result = self.export()
        with zipfile.ZipFile(result['path']) as archive:
            content = archive.read('word/document.xml')
            self.assertIn(b'10.1234/example', content)
            self.assertIn(b'https://example.org/project', content)

    def test_missing_custom_name_requires_topic(self):
        self.config.update(custom_name='', presenter='legacy')
        with self.assertRaisesRegex(ValueError,'自定义分享名称'):self.export()

    def test_custom_filename(self):
        self.config['custom_name']='组会分享.docx'
        self.assertEqual(Path(self.export()['path']).name, '组会分享.docx')

    def test_default_topic_filename(self):
        self.assertEqual(Path(self.export()['path']).name, '20261030-文献导读-研究主题.docx')

    def test_invalid_filename(self):
        self.config['custom_name']='../escape.docx'
        with self.assertRaisesRegex(ValueError,'非法'):self.export()

    def test_auto_plan(self):
        self.source.write_text('# 中文题目\n\n科学问题是知识缺口。\n\n实验设计使用模型与对照。\n\n创新点是首次验证。\n\n关键数据表明结果显著。\n\n该变化持续。\n\n总结与反思涉及局限。\n\n通讯作者来自实验室。',encoding='utf-8')
        self.plan=auto_plan(inspect_source(self.source))
        self.assertEqual(self.plan['sections']['evidence'], ['P0004','P0005'])
        self.assertEqual(self.plan['sections']['authors'], ['P0007'])
        self.assertEqual(self.export()['paragraph_count'],7)

    def test_auto_plan_cli(self):
        self.source.write_text(
            '---\ntitle: 中文题目\npaperTitle: English title\n---\n\n'
            '科学问题与背景。\n\n实验设计与对照。\n\n创新点。\n\n关键数据。\n\n总结与反思。\n\n通讯作者简介。',
            encoding='utf-8')
        config=self.root/'config.yaml'
        config.write_text('word_export:\n  custom_name: configured\n',encoding='utf-8')
        result=subprocess.run([sys.executable, str(SKILL/'scripts/export_reading_doc.py'),
                               str(self.root), '--config', str(config), '--auto-plan',
                               '--name', '组会主题.docx'], capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout.decode('utf-8',errors='replace'))
        self.assertTrue((self.root/'组会主题.docx').is_file())
        plan=json.loads((self.root/'.paper-workflow/word-plan.json').read_text(encoding='utf-8'))
        self.assertEqual(set(plan['sections']),set(SECTION_KEYS))

    def test_auto_plan_requires_all_sections(self):
        with self.assertRaisesRegex(ValueError,'缺少栏目'):
            auto_plan(inspect_source(self.source))

    def test_archive_requires_visual_review_and_detects_changed_word(self):
        archive=self.root/'archive';facts,_=make_archive(archive)
        source=archive/'05.文献轮讲归档.md'
        front=source.read_text(encoding='utf-8').split('---\n',2)[:2]
        source.write_text('---\n'+front[1]+'---\n\n'+self.source.read_text(encoding='utf-8'),encoding='utf-8')
        plan=copy.deepcopy(self.plan);plan['source_sha256']=inspect_source(source)['source_sha256']
        self.config['custom_name']='学术分享.docx'
        receipt=build(source,plan,facts['paper'],self.config,archive,date='20261030')
        cfg={'vault_root':str(self.root),'word_export':{'enabled':True}}
        write_json(archive/'.paper-workflow/word-export.json',receipt)
        self.assertEqual(validate(archive,cfg)['status'],'fail')
        receipt['checks']['visual_audit']='pass';receipt['renderer']='test renderer';receipt['reviewed_pages']=1
        write_json(archive/'.paper-workflow/word-export.json',receipt)
        self.assertEqual(validate(archive,cfg)['errors'],[])
        with Path(receipt['path']).open('ab') as stream:stream.write(b'changed')
        self.assertTrue(any('Word 文件已变化' in err for err in validate(archive,cfg)['errors']))

if __name__=='__main__':unittest.main()
