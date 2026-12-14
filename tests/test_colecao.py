import json
import re
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/organizar-computador'))
sys.path.insert(0, str(ROOT / 'scripts'))
import organizar as org
import colecao


class Collection(unittest.TestCase):
    def test_distribution(self):
        colecao.run('validar')

    def test_standalone_guide(self):
        guide = (ROOT / 'INSTRUCOES.md').read_bytes()
        self.assertEqual(guide, (ROOT / 'plugin/INSTRUCOES.md').read_bytes())
        self.assertFalse((ROOT / 'skills/coordenar-trabalho').exists())
        version = (ROOT / 'VERSION').read_text().strip()
        with colecao.ZipFile(ROOT / 'dist' / f'metodo-ia-universal-v{version}.zip') as package:
            self.assertEqual(guide, package.read('INSTRUCOES.md'))
            self.assertFalse(any('coordenar-trabalho' in name for name in package.namelist()))

    def test_activation(self):
        version = (ROOT / 'VERSION').read_text().strip()
        for name in ('INSTRUCOES.md', 'NUCLEO.md'):
            self.assertIn(f'> Versão {version} ', (ROOT / name).read_text(encoding='utf-8'))
        self.assertLessEqual(len((ROOT / 'NUCLEO.md').read_text(encoding='utf-8').strip()), colecao.NUCLEO_MAX)
        hooks = json.loads((ROOT / 'plugin/hooks/hooks.json').read_bytes())
        entry = hooks['hooks']['SessionStart'][0]
        self.assertIn('startup', entry['matcher'])
        self.assertIn('compact', entry['matcher'])
        self.assertIn('${CLAUDE_PLUGIN_ROOT}/INSTRUCOES.md', entry['hooks'][0]['command'])
        guide = (ROOT / 'INSTRUCOES.md').read_bytes()
        with colecao.ZipFile(ROOT / 'dist' / f'metodo-ia-v{version}.plugin') as package:
            self.assertIn('hooks/hooks.json', package.namelist())
        with colecao.ZipFile(ROOT / 'dist' / f'metodo-ia-universal-v{version}.zip') as package:
            self.assertEqual(guide, package.read('AGENTS.md'))
            for name in ('NUCLEO.md', 'INSTALAR.md'):
                self.assertEqual((ROOT / name).read_bytes(), package.read(name))
            self.assertIn('INSTALAR.md', package.read('LEIAME.md').decode('utf-8'))

    def test_install_preserves_existing_text(self):
        text = (ROOT / 'INSTALAR.md').read_text(encoding='utf-8')
        for rule in ('<!-- metodo-ia:inicio X.Y.Z -->', '<!-- metodo-ia:fim -->', 'nunca acrescente um segundo bloco',
                     'não corte nada da pessoa', 'Nunca limpe o campo', '# Método IA (versão curta)'):
            self.assertIn(rule, text)
        for old in ('limpar o campo de instruções', 'copie o do pacote para a raiz'):
            self.assertNotIn(old, text)
        self.assertTrue((ROOT / 'NUCLEO.md').read_text(encoding='utf-8').startswith('# Método IA (versão curta)\n'))

    def test_install_scope_and_commands(self):
        install = (ROOT / 'INSTALAR.md').read_text(encoding='utf-8')
        for fact in ('--scope local', '--scope project', 'claude plugin update metodo-ia@calebemg-skills',
                     '/metodo-ia:retomar', 'AGENTS.override.md', '`$retomar`'):
            self.assertIn(fact, install)
        guide = (ROOT / 'plugin/README.md').read_text(encoding='utf-8')
        self.assertFalse([c for c in re.findall(r'`/([a-z-]+)`', guide) if c in
                          {p.parent.name for p in (ROOT / 'fluxos').glob('*/SKILL.md')} |
                          {p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md')}])

    def test_portable(self):
        for folder in ('skills', 'fluxos'):
            for file in (ROOT / folder).glob('*/SKILL.md'):
                self.assertNotRegex(file.read_text(encoding='utf-8').lower(),
                                    r'claude|chatgpt|gemini|copilot|codex|anthropic|95%')

    def test_sequence(self):
        s = (ROOT / 'fluxos/novo-projeto/SKILL.md').read_text(encoding='utf-8')
        self.assertEqual(s.count('**Pesquisar**'), 1)
        self.assertLess(s.index('Pesquisar'), s.index('Especificar'))

    def test_scenarios(self):
        cases = json.loads((ROOT / 'tests/cenarios.json').read_bytes())
        self.assertEqual(set(cases), {f.parent.name for f in (ROOT/'skills').glob('*/SKILL.md')})
        for pair in cases.values():
            self.assertFalse(set(pair['sim']) & set(pair['nao']))


class Organizer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.a = self.root / 'ação.txt'
        self.a.write_bytes(b'abc')
        self.b = self.root / 'pasta/b'
        self.item = dict(origem=self.a.name, destino='pasta/b', classe='texto')
        self.data = org.plan(self.root, [self.item])

    def apply(self, undo=False):
        org.execute(self.root, self.data, self.db, undo)

    def test_roundtrip(self):
        self.assertFalse(self.b.exists())
        self.apply()
        self.apply()
        self.assertFalse(self.a.exists())
        self.apply(True)
        self.assertEqual(self.a.read_bytes(), b'abc')
        self.assertFalse(self.b.exists())

    def test_changed_source(self):
        stamp = self.a.stat().st_mtime_ns
        self.a.write_bytes(b'xyz')
        os.utime(self.a, ns=(stamp, stamp))
        with self.assertRaises(ValueError):
            self.apply()

    def test_changed_destination(self):
        self.apply()
        self.b.write_bytes(b'new')
        with self.assertRaises(ValueError):
            self.apply(True)
        self.assertEqual(self.b.read_bytes(), b'new')

    def test_collision(self):
        self.apply()
        self.a.write_bytes(b'new')
        with self.assertRaises(ValueError):
            self.apply(True)
        self.assertEqual(self.a.read_bytes(), b'new')
        self.assertTrue(self.b.exists())

    def test_escape(self):
        for name in ['../escape', '/outside', '.git/config', '_registro-organizacao/x']:
            with self.assertRaises(ValueError):
                org.path(self.root, name)

    @unittest.skipIf(os.name == 'nt', 'No Windows o movimento usa rename')
    def test_interrupted_link(self):
        with patch.object(Path, 'unlink', side_effect=OSError):
            with self.assertRaises(OSError):
                self.apply()
        self.assertTrue(self.a.samefile(self.b))
        self.apply()
        self.apply(True)
        self.assertEqual(self.a.read_bytes(), b'abc')

    @unittest.skipUnless(os.name == 'nt', 'Renomeação exclusiva do Windows')
    def test_interrupted_rename(self):
        rename = os.rename

        def interrupt(a, b):
            rename(a, b)
            raise OSError('Interrupção antes de concluir o registro')

        with patch.object(os, 'rename', side_effect=interrupt):
            with self.assertRaisesRegex(OSError, 'Interrupção'):
                self.apply()
        self.assertFalse(self.a.exists())
        self.assertEqual(self.b.read_bytes(), b'abc')
        self.apply()
        self.apply(True)
        self.assertEqual(self.a.read_bytes(), b'abc')
        self.assertFalse(self.b.exists())

    def test_destination_appears_during_move(self):
        operation = 'rename' if os.name == 'nt' else 'link'
        move = getattr(os, operation)

        def collide(a, b):
            b.write_bytes(b'outro')
            move(a, b)

        with patch.object(os, operation, side_effect=collide):
            with self.assertRaises(FileExistsError):
                self.apply()
        self.assertEqual(self.a.read_bytes(), b'abc')
        self.assertEqual(self.b.read_bytes(), b'outro')
        with self.assertRaises(ValueError):
            self.apply()

    def test_no_approval(self):
        plan = self.root / 'plan.json'
        plan.write_text(json.dumps(self.data))
        with patch.object(sys, 'argv', ['org', 'mover', str(self.root), str(plan)]):
            with self.assertRaises(ValueError):
                org.main()
        self.assertTrue(self.a.exists())
