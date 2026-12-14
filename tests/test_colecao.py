import json
import re
import os
import shutil
from pathlib import Path
import sqlite3
import subprocess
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

    def test_licenses(self):
        version = (ROOT / 'VERSION').read_text().strip()
        expected = {'LICENSE': (ROOT / 'LICENSE').read_bytes()}
        for file in (ROOT / 'LICENSES').iterdir():
            expected[f'LICENSES/{file.name}'] = file.read_bytes()
        self.assertEqual(set(expected), {'LICENSE', 'LICENSES/CC-BY-NC-SA-4.0.txt',
                                         'LICENSES/PolyForm-Noncommercial-1.0.0.txt'})
        self.assertIn('Required Notice: Copyright', expected['LICENSE'].decode())
        for name, data in expected.items():
            self.assertEqual(data, (ROOT / 'plugin' / name).read_bytes(), name)
        for manifest in ('plugin/.claude-plugin/plugin.json', '.claude-plugin/marketplace.json'):
            data = json.loads((ROOT / manifest).read_bytes())
            entry = data if manifest.startswith('plugin/') else data['plugins'][0]
            self.assertEqual(entry['license'], colecao.SPDX)
        with tempfile.TemporaryDirectory() as tmp:
            root = copy_repo(Path(tmp) / 'repo')
            colecao.run('pacote', 'organizar-computador', root=root)
            individual = next((root / 'dist/individuais').glob('organizar-computador-v*.zip'))
            for package in (ROOT / 'dist' / f'metodo-ia-universal-v{version}.zip',
                            ROOT / 'dist' / f'metodo-ia-v{version}.plugin', individual):
                with colecao.ZipFile(package) as z:
                    for name, data in expected.items():
                        self.assertEqual(data, z.read(name), f'{package.name}: {name}')

    def test_module_origin(self):
        for folder in ('skills', 'fluxos'):
            for file in (ROOT / folder).glob('*/SKILL.md'):
                self.assertRegex(file.read_text(encoding='utf-8'),
                                 r'(?m)^> Versão \d+\.\d+ · \d{4}-\d{2}-\d{2} · Fonte: github\.com/CalebeMG/skills')
        with tempfile.TemporaryDirectory() as tmp:
            src = ROOT / 'fluxos/retomar/SKILL.md'
            broken = Path(tmp) / 'retomar/SKILL.md'
            broken.parent.mkdir()
            broken.write_text(src.read_text(encoding='utf-8').replace(' · Fonte: github.com/CalebeMG/skills', ''),
                              encoding='utf-8')
            with self.assertRaises(ValueError):
                colecao.module_version(broken)

    def test_try_now(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        nucleo = (ROOT / 'NUCLEO.md').read_text(encoding='utf-8')
        install = (ROOT / 'INSTALAR.md').read_text(encoding='utf-8')
        self.assertIn(nucleo.strip(), readme)
        self.assertLess(readme.index('## Experimente agora'), readme.index('## Instalar no projeto'))
        colecao.same_request(readme, install)
        self.assertEqual(colecao.try_now(readme, nucleo), readme)
        self.assertNotEqual(colecao.try_now(readme, nucleo.replace('Antes de agir', 'Antes de tudo')), readme)
        with self.assertRaises(ValueError):
            colecao.same_request(readme, install.replace('controlar meus gastos?', 'controlar as compras?'))
        version = (ROOT / 'VERSION').read_text().strip()
        with colecao.ZipFile(ROOT / 'dist' / f'metodo-ia-universal-v{version}.zip') as package:
            self.assertIn(nucleo.strip(), package.read('LEIAME.md').decode('utf-8'))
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

    def test_guide_harmony(self):
        text = lambda rel: (ROOT / rel).read_text(encoding='utf-8')
        self.assertIn('aprovação ou delegação, sim', text('NUCLEO.md'))
        self.assertIn('Preferência não autoriza execução', text('NUCLEO.md'))
        self.assertIn('Numa saída de formato exato', text('INSTRUCOES.md'))
        self.assertIn('se permitido e útil', text('fluxos/novo-projeto/SKILL.md'))
        self.assertIn('formato exato', text('skills/licoes-aprendidas/SKILL.md').split('---')[1])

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
        data = json.loads((ROOT / 'tests/cenarios.json').read_bytes())
        skills = sorted(f.parent.name for f in (ROOT / 'skills').glob('*/SKILL.md'))
        flows = sorted(f.parent.name for f in (ROOT / 'fluxos').glob('*/SKILL.md'))
        colecao.scenarios(data, skills, flows)
        self.assertEqual({c['modulo'] for c in data['casos']}, set(skills + flows))

    def test_scenarios_reject(self):
        data = json.loads((ROOT / 'tests/cenarios.json').read_bytes())
        skills = sorted(f.parent.name for f in (ROOT / 'skills').glob('*/SKILL.md'))
        flows = sorted(f.parent.name for f in (ROOT / 'fluxos').glob('*/SKILL.md'))
        repeated = json.loads(json.dumps(data))
        repeated['casos'].append(dict(repeated['casos'][0]))
        without_flow = json.loads(json.dumps(data))
        without_flow['casos'] = [c for c in without_flow['casos'] if c['modulo'] != 'retomar']
        no_reference = json.loads(json.dumps(data))
        no_reference['tarefas'][0]['referencia'] = ' '
        for broken in (repeated, without_flow, no_reference):
            with self.assertRaises(ValueError):
                colecao.scenarios(broken, skills, flows)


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

    def logged(self):
        return self.db.execute('SELECT id, estado FROM log ORDER BY rowid').fetchall()

    def test_destination_parent_is_file(self):
        (self.root / 'pasta').write_bytes(b'nota')
        with self.assertRaisesRegex(ValueError, 'ancestral'):
            org.plan(self.root, [self.item])
        self.assertEqual((self.root / 'pasta').read_bytes(), b'nota')
        self.assertEqual(self.a.read_bytes(), b'abc')

    def test_parent_becomes_file_after_plan(self):
        (self.root / 'pasta').write_bytes(b'nota')
        with self.assertRaisesRegex(ValueError, 'ancestral'):
            self.apply()
        self.assertEqual(self.logged(), [])
        self.assertEqual(self.a.read_bytes(), b'abc')
        self.assertEqual((self.root / 'pasta').read_bytes(), b'nota')

    def test_batch_checked_before_first_move(self):
        c = self.root / 'c.txt'
        c.write_bytes(b'c')
        data = org.plan(self.root, [self.item, dict(origem='c.txt', destino='outra/c.txt', classe='texto')])
        (self.root / 'outra').write_bytes(b'nota')
        with self.assertRaisesRegex(ValueError, 'ancestral'):
            org.execute(self.root, data, self.db)
        self.assertEqual(self.logged(), [])
        self.assertTrue(self.a.exists() and c.exists() and not self.b.exists())

    def test_later_conflict_stops_at_item(self):
        c = self.root / 'c.txt'
        c.write_bytes(b'c')
        data = org.plan(self.root, [self.item, dict(origem='c.txt', destino='outra/c.txt', classe='texto')])
        (self.root / 'outra').mkdir()
        (self.root / 'outra/c.txt').write_bytes(b'ocupado')
        with self.assertRaisesRegex(ValueError, 'Arquivo diferente'):
            org.execute(self.root, data, self.db)
        self.assertEqual(self.logged(), [(1, 'movendo'), (1, 'concluído')])
        self.assertEqual(self.b.read_bytes(), b'abc')
        self.assertEqual(c.read_bytes(), b'c')
        self.assertEqual((self.root / 'outra/c.txt').read_bytes(), b'ocupado')

    def test_undo_when_origin_parent_is_file(self):
        (self.root / 'orig').mkdir()
        a = self.root / 'orig/a.txt'
        a.write_bytes(b'abc')
        data = org.plan(self.root, [dict(origem='orig/a.txt', destino='pasta/a.txt', classe='texto')])
        org.execute(self.root, data, self.db)
        (self.root / 'orig').rmdir()
        (self.root / 'orig').write_bytes(b'nota')
        with self.assertRaisesRegex(ValueError, 'ancestral'):
            org.execute(self.root, data, self.db, True)
        self.assertEqual(self.logged()[-1], (1, 'concluído'))
        self.assertEqual((self.root / 'pasta/a.txt').read_bytes(), b'abc')
        self.assertEqual((self.root / 'orig').read_bytes(), b'nota')

    def test_no_approval(self):
        plan = self.root / 'plan.json'
        plan.write_text(json.dumps(self.data))
        with patch.object(sys, 'argv', ['org', 'mover', str(self.root), str(plan)]):
            with self.assertRaises(ValueError):
                org.main()
        self.assertTrue(self.a.exists())


def hook_shell():
    """O bash que o Claude Code usa: no Windows, o do Git (o bash.exe do sistema é o do WSL)."""
    if os.name != 'nt':
        return shutil.which('bash')
    git = shutil.which('git')
    if git:
        for candidate in (Path(git).parents[1] / 'bin/bash.exe', Path(git).parents[1] / 'usr/bin/bash.exe'):
            if candidate.exists():
                return str(candidate)
    return None


def copy_repo(dest):
    shutil.copytree(ROOT, dest, ignore=shutil.ignore_patterns('.git', '__pycache__', 'individuais'))
    return dest


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*') if p.is_file()}


class Publication(unittest.TestCase):
    """Montagem que valida antes de gravar e não regrava versões publicadas."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = copy_repo(self.base / 'repo')
        self.ver = (self.root / 'VERSION').read_text().strip()

    def edit_skill(self, root):
        skill = root / 'skills/criar-skill/SKILL.md'
        skill.write_bytes(skill.read_bytes() + b'\nLinha de teste.\n')

    def new_version(self, root, ver='9.9.9'):
        (root / 'VERSION').write_text(ver + '\n')
        readme = root / 'README.md'
        text = readme.read_text(encoding='utf-8')
        readme.write_text(text.replace(f'v{self.ver}.', f'v{ver}.'), encoding='utf-8', newline='\n')

    def assertFailsUnchanged(self, action, pattern, choice=None):
        before = snapshot(self.root)
        with self.assertRaisesRegex(ValueError, pattern):
            colecao.run(action, choice, root=self.root)
        self.assertEqual(before, snapshot(self.root))

    def test_version_without_link_changes_nothing(self):
        (self.root / 'VERSION').write_text('9.9.9\n')
        self.assertFailsUnchanged('montar', 'README sem o link')

    def test_nucleo_over_limit_changes_nothing(self):
        nucleo = self.root / 'NUCLEO.md'
        nucleo.write_bytes(nucleo.read_bytes() + b'x' * colecao.NUCLEO_MAX)
        self.assertFailsUnchanged('montar', 'NUCLEO.md passa')

    def test_published_version_is_not_rewritten(self):
        self.edit_skill(self.root)
        self.assertFailsUnchanged('montar', 'já existe com outro conteúdo')

    def test_changed_published_package_is_detected(self):
        target = self.root / 'dist/metodo-ia-universal-v1.5.0.zip'
        with colecao.ZipFile(target, 'a') as z:
            z.writestr('extra.md', b'alterado')
        self.assertFailsUnchanged('validar', 'mudou depois de publicado')
        self.assertFailsUnchanged('montar', 'mudou depois de publicado')

    def test_unknown_module(self):
        self.assertFailsUnchanged('pacote', 'Módulo desconhecido', 'nao-existe')

    def test_unchanged_build_is_a_no_op(self):
        before = snapshot(self.root)
        colecao.run('montar', root=self.root)
        self.assertEqual(before, snapshot(self.root))

    def test_new_version_keeps_previous(self):
        old = {n: b for n, b in snapshot(self.root / 'dist').items() if n != colecao.SUMS}
        self.edit_skill(self.root)
        self.new_version(self.root)
        colecao.run('montar', root=self.root)
        colecao.run('validar', root=self.root)
        after = snapshot(self.root / 'dist')
        for name, data in old.items():
            self.assertEqual(data, after[name], name)
        for name in ('metodo-ia-universal-v9.9.9.zip', 'metodo-ia-v9.9.9.plugin'):
            self.assertIn(name, colecao.read_sums(self.root / 'dist'))
        with colecao.ZipFile(self.root / 'dist/metodo-ia-v9.9.9.plugin') as package:
            self.assertIn(b'Linha de teste.', package.read('skills/criar-skill/SKILL.md'))

    def test_reproducible(self):
        other = copy_repo(self.base / 'outro')
        for root in (self.root, other):
            self.edit_skill(root)
            self.new_version(root)
            colecao.run('montar', root=root)
        for name in ('metodo-ia-universal-v9.9.9.zip', 'metodo-ia-v9.9.9.plugin'):
            first, second = self.root / 'dist' / name, other / 'dist' / name
            # Contrato: mesmo conteúdo. Na mesma máquina, os bytes também coincidem.
            self.assertEqual(colecao.zip_entries(first), colecao.zip_entries(second))
            self.assertEqual(first.read_bytes(), second.read_bytes())


class Integrity(unittest.TestCase):
    """Limites de nome e descrição, módulos citados e hook do guia."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = copy_repo(self.base / 'repo')

    def assertInvalid(self, pattern):
        with self.assertRaisesRegex(ValueError, pattern):
            colecao.run('validar', root=self.root)

    def set_hook(self, change):
        path = self.root / 'plugin/hooks/hooks.json'
        data = json.loads(path.read_bytes())
        change(data)
        path.write_text(json.dumps(data), encoding='utf-8')

    def write_skill(self, name, description='Use para testar.'):
        folder = self.root / 'skills' / name
        folder.mkdir()
        (folder / 'SKILL.md').write_text(
            f'---\nname: {name}\ndescription: {description}\n---\n\n> Versão 1.0 · teste\n', encoding='utf-8')

    def test_hook_that_only_prints_the_path(self):
        def change(data):
            data['hooks']['SessionStart'][0]['hooks'][0]['command'] = 'echo "${CLAUDE_PLUGIN_ROOT}/INSTRUCOES.md"'
        self.set_hook(change)
        self.assertInvalid('Hook diferente')

    def test_extra_hook_event(self):
        self.set_hook(lambda data: data['hooks'].update(PreToolUse=[]))
        self.assertInvalid('só o SessionStart')

    def test_name_over_limit(self):
        self.write_skill('a' * 65)
        self.assertInvalid('nome passa de 64')

    def test_name_with_double_hyphen(self):
        self.write_skill('a--b')
        self.assertInvalid('a--b')

    def test_description_over_limit(self):
        self.write_skill('descricao-longa', 'x' * 1025)
        self.assertInvalid('descrição passa de 1024')

    def test_cited_module_must_exist(self):
        flow = self.root / 'fluxos/retomar/SKILL.md'
        flow.write_bytes(flow.read_bytes() + b'\n3. **Conferir** \xe2\x80\x94 **skill-inexistente**.\n')
        self.assertInvalid('skill-inexistente')

    @unittest.skipUnless(hook_shell(), 'Sem o bash que o Claude Code usa para executar o hook')
    def test_hook_output_is_the_whole_guide(self):
        plugin = self.root / 'plugin'
        env = dict(os.environ, CLAUDE_PLUGIN_ROOT=plugin.as_posix())

        def run(command):
            done = subprocess.run([hook_shell(), '-c', command], env=env, capture_output=True, timeout=10)
            self.assertEqual(done.returncode, 0, done.stderr.decode(errors='replace'))
            return done.stdout

        guide = (ROOT / 'INSTRUCOES.md').read_bytes()
        self.assertEqual(run(colecao.HOOK_COMMAND), guide)
        self.assertNotEqual(run('echo "${CLAUDE_PLUGIN_ROOT}/INSTRUCOES.md"'), guide)


class DeclaredContent(unittest.TestCase):
    """Os pacotes levam só arquivos declarados; uma nota imprevista para a montagem."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = copy_repo(Path(tmp.name) / 'repo')

    def assertBlocked(self, note, individual=True):
        note.write_text('Nota fictícia: não deve ser publicada.\n', encoding='utf-8')
        before = snapshot(self.root)
        actions = [('validar', None), ('montar', None)] + ([('pacote', '--all')] if individual else [])
        for action, choice in actions:
            with self.subTest(action=action):
                with self.assertRaisesRegex(ValueError, 'não declarados|fora das fontes'):
                    colecao.run(action, choice, root=self.root)
        self.assertEqual(before, snapshot(self.root))
        for package in (self.root / 'dist').rglob('*'):
            if package.suffix in ('.zip', '.plugin'):
                with colecao.ZipFile(package) as z:
                    self.assertFalse(any(note.name in n for n in z.namelist()), package)

    def test_note_in_skill(self):
        self.assertBlocked(self.root / 'skills/memoria-do-projeto/nota-ficticia.md')

    def test_note_in_flow(self):
        self.assertBlocked(self.root / 'fluxos/retomar/nota-ficticia.md')

    def test_note_in_plugin(self):
        # Os pacotes individuais saem das fontes, não de plugin/.
        self.assertBlocked(self.root / 'plugin/nota-ficticia.md', individual=False)

    def test_note_in_plugin_copy_is_not_deleted(self):
        self.assertBlocked(self.root / 'plugin/skills/retomar/nota-ficticia.md', individual=False)
        self.assertTrue((self.root / 'plugin/skills/retomar/nota-ficticia.md').exists())

    def test_declared_files_still_packaged(self):
        with colecao.ZipFile(ROOT / 'dist' / f"metodo-ia-v{(ROOT / 'VERSION').read_text().strip()}.plugin") as z:
            names = set(z.namelist())
        self.assertTrue({'skills/organizar-computador/organizar.py', 'skills/organizar-computador/USO.md',
                         'hooks/hooks.json', '.claude-plugin/icon.png'} <= names)


class Dependencies(unittest.TestCase):
    """Cada distribuição de um fluxo é utilizável sozinha ou anuncia o pré-requisito."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = copy_repo(Path(tmp.name) / 'repo')
        old = (self.root / 'VERSION').read_text().strip()
        (self.root / 'VERSION').write_text('9.9.9\n')
        readme = self.root / 'README.md'
        readme.write_text(readme.read_text(encoding='utf-8').replace(f'v{old}.', 'v9.9.9.'),
                          encoding='utf-8', newline='\n')

    def edit(self, rel, old, new):
        path = self.root / rel
        text = path.read_text(encoding='utf-8')
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding='utf-8', newline='\n')

    def test_each_distribution_alone(self):
        colecao.run('montar', root=self.root)
        colecao.run('pacote', '--all', root=self.root)
        with colecao.ZipFile(self.root / 'dist/metodo-ia-universal-v9.9.9.zip') as z:
            universal = {n: z.read(n).decode('utf-8') for n in z.namelist()}
        for flow in (self.root / 'fluxos').iterdir():
            required, optional = colecao.requires(flow / 'SKILL.md')
            self.assertTrue(required, flow.name)
            self.assertTrue(universal[f'colar/{flow.name}.md'].startswith('> Requer: '), flow.name)
            for dep in required:
                self.assertIn(f'colar/{dep}.md', universal)
            package, = (self.root / 'dist/individuais').glob(f'{flow.name}-v*.zip')
            with colecao.ZipFile(package) as z:
                names = set(z.namelist())
                pasted = z.read('colar.md').decode('utf-8')
            for dep in required:
                self.assertIn(f'{dep}/SKILL.md', names)
                self.assertIn(universal[f'colar/{dep}.md'], pasted)
        with colecao.ZipFile(self.root / 'dist/metodo-ia-v9.9.9.plugin') as z:
            self.assertEqual(z.read('skills/criar-skill/modelo.md'), (ROOT / 'templates/SKILL.md').read_bytes())

    def test_flow_must_declare_cited_skill(self):
        self.edit('fluxos/salvar-memoria/SKILL.md', 'sem esperar o próximo marco.',
                  'sem esperar o próximo marco, com **revisar-entrega**.')
        with self.assertRaisesRegex(ValueError, 'declare em metadata'):
            colecao.run('validar', root=self.root)

    def test_unknown_dependency(self):
        self.edit('fluxos/retomar/SKILL.md', 'opcional: "projeto-sdd"', 'opcional: "projeto-sdd skill-inexistente"')
        with self.assertRaisesRegex(ValueError, 'dependência inválida'):
            colecao.run('validar', root=self.root)

    def test_template_copy_in_sync(self):
        self.edit('templates/SKILL.md', 'Situação 1', 'Situação um')
        with self.assertRaisesRegex(ValueError, 'modelo.md difere'):
            colecao.run('validar', root=self.root)
