"""Monta e valida a coleção a partir de fontes portáteis.

Tudo é calculado e conferido em memória antes de gravar. Se uma checagem falha,
nada muda no repositório. Um pacote já publicado em dist/ não é regravado com
outro conteúdo: uma mudança exige nova versão.
"""
import argparse
import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import yaml

ROOT = Path(__file__).resolve().parents[1]
NUCLEO_MAX = 1500
NAME_MAX, DESCRIPTION_MAX = 64, 1024  # limites da especificação Agent Skills
# O hook é comparado com este texto, nunca executado a partir do hooks.json de uma contribuição.
HOOK_COMMAND = 'cat "${CLAUDE_PLUGIN_ROOT}/INSTRUCOES.md"'
HOOK_MATCHER = 'startup|resume|clear|compact'
# Só estes arquivos entram nos pacotes. Um arquivo fora da lista faz a validação falhar.
MODULE_FILES = {'organizar-computador': {'USO.md', 'organizar.py'}, 'criar-skill': {'modelo.md'}}
PLUGIN_FILES = {'.claude-plugin/plugin.json', '.claude-plugin/icon.png', 'INSTRUCOES.md', 'README.md',
                'agents/revisor.md', 'hooks/hooks.json', 'LICENSE', 'LICENSES/CC-BY-NC-SA-4.0.txt',
                'LICENSES/PolyForm-Noncommercial-1.0.0.txt'}
SUMS = 'SHA256SUMS'
SPDX = 'CC-BY-NC-SA-4.0 AND PolyForm-Noncommercial-1.0.0'


def require(ok, msg):
    if not ok:
        raise ValueError(str(msg))


def files(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob('*')
            if p.is_file() and '__pycache__' not in p.parts and p.name != '.DS_Store'}


def header(p):
    raw = p.read_text(encoding='utf-8')
    first, meta, body = raw.split('---', 2)
    data = yaml.safe_load(meta)
    require(not first and all(isinstance(data[k], str) and data[k].strip()
                              for k in ('name', 'description')), p)
    if p.name == 'SKILL.md':
        require(len(data['name']) <= NAME_MAX, f'{p}: nome passa de {NAME_MAX} caracteres')
        require(len(data['description'].strip()) <= DESCRIPTION_MAX,
                f'{p}: descrição passa de {DESCRIPTION_MAX} caracteres')
    if p.name == 'SKILL.md' and p.parent.name != 'templates':
        require(data['name'] == p.parent.name and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', data['name']), p)
    return body.strip() + '\n'


TIPOS = ('positivo', 'negativo', 'controle-proximo', 'ambiguo', 'inedito')


def scenarios(data, skills, flows):
    """Confere IDs, tipos e cobertura dos casos de avaliação."""
    cases, tasks = data['casos'], data['tarefas']
    ids = [c['id'] for c in cases] + [t['id'] for t in tasks]
    require(len(ids) == len(set(ids)), 'cenarios.json: ID repetido')
    for c in cases:
        require(re.fullmatch(r'[a-z0-9-]+-\d{2}', c['id']) and c['id'].startswith(c['modulo'] + '-'), c['id'])
        require(c['modulo'] in skills + flows and c['tipo'] in TIPOS, c['id'])
        require(c['pedido'].strip() and c['esperado'].strip(), c['id'])
    for name in skills + flows:
        mine = [c for c in cases if c['modulo'] == name]
        pos = {c['pedido'] for c in mine if c['tipo'] == 'positivo'}
        neg = {c['pedido'] for c in mine if c['tipo'] in ('negativo', 'controle-proximo')}
        least = 2 if name in skills else 1
        require(len(pos) >= least and len(neg) >= least and not pos & neg, f'cenarios.json: {name}')
    require(set(TIPOS) == {c['tipo'] for c in cases}, 'cenarios.json: falta um tipo de caso')
    for t in tasks:
        require(re.fullmatch(r'T-[A-Z0-9-]+', t['id']) and t['pedido'].strip() and t['referencia'].strip()
                and t['criterios'], t['id'])


def module_version(p):
    """Versão de um módulo; exige versão, data e origem na linha do cabeçalho."""
    version = re.search(r'^> Versão (\d+\.\d+(?:\.\d+)?) · \d{4}-\d{2}-\d{2} · Fonte: \S+',
                        header(p), re.M)
    require(version, f'{p}: cabeçalho sem versão, data ou Fonte')
    return version[1]


TRY_NOW = '## Experimente agora'
BLOCK = re.compile(r'<!-- nucleo:inicio -->\n```text\n.*?\n```\n<!-- nucleo:fim -->', re.S)


def same_request(readme, install):
    """O pedido de exemplo do README é o mesmo do teste do passo 5 do INSTALAR.md."""
    request = re.search(r'^### 5\..*?^> ([^\n]+)$', install, re.M | re.S)
    section = readme.split(TRY_NOW, 1)[-1].split('\n## ', 1)[0]
    require(request and f'\n> {request[1]}\n' in section,
            'O pedido de exemplo do README difere do teste do INSTALAR.md')


def try_now(readme, nucleo):
    """Devolve o README com a cópia exata de NUCLEO.md na seção Experimente agora."""
    require(TRY_NOW in readme and len(BLOCK.findall(readme)) == 1, 'README sem a seção Experimente agora')
    block = f'<!-- nucleo:inicio -->\n```text\n{nucleo.strip()}\n```\n<!-- nucleo:fim -->'
    return BLOCK.sub(lambda _: block, readme)


def requires(p):
    """Dependências declaradas em metadata: requer (obrigatórias) e opcional."""
    meta = yaml.safe_load(p.read_text(encoding='utf-8').split('---', 2)[1]).get('metadata') or {}
    return tuple(str(meta.get(key, '')).split() for key in ('requer', 'opcional'))


def stamp(path, ver, build):
    """Devolve o texto com a versão carimbada, sem gravar."""
    raw = path.read_bytes()
    text = raw.decode('utf-8')
    if build:
        text = re.sub(r'^> Versão \d+\.\d+\.\d+ ', f'> Versão {ver} ', text, count=1, flags=re.M)
    require(f'> Versão {ver} ' in text, f'{path.name}: versão diferente de VERSION')
    return text.encode('utf-8')


def zip_bytes(entries):
    with tempfile.SpooledTemporaryFile() as tmp:
        with ZipFile(tmp, 'w') as z:
            for name, data in sorted(entries.items()):
                z.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
        tmp.seek(0)
        return tmp.read()


def zip_entries(path):
    with ZipFile(path) as z:
        names = z.namelist()
        return {n: z.read(n) for n in names}, len(names)


def published(target, entries):
    """Confere se o pacote existente tem exatamente o conteúdo calculado."""
    if not target.exists():
        return False
    found, count = zip_entries(target)
    require(count == len(entries) and found == entries,
            f'{target.name} já existe com outro conteúdo. Um pacote publicado não muda: '
            'aumente a versão (VERSION ou a da skill) e monte de novo.')
    return True


def sums_text(lines):
    return ''.join(f'{h}  {n}\n' for n, h in sorted(lines.items())).encode()


def read_sums(dist):
    path = dist / SUMS
    lines = {}
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            digest, name = line.split('  ', 1)
            require(re.fullmatch('[0-9a-f]{64}', digest) and name not in lines, f'{SUMS}: {line}')
            lines[name] = digest
    return lines


def packages(dist):
    return sorted(p.name for p in dist.glob('*') if p.suffix in ('.zip', '.plugin'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def commit(root, texts, archives, skills_tree, record=False):
    """Grava o que foi calculado. Só é chamada depois de todas as checagens."""
    dist = root / 'dist'
    with tempfile.TemporaryDirectory(dir=root) as temp:
        stage = Path(temp)
        staged = {}
        for target, entries in archives.items():
            data = zip_bytes(entries)
            tmp = stage / target.name
            tmp.write_bytes(data)
            require(zip_entries(tmp)[0] == entries, target)
            staged[target] = tmp
        if record:
            sums = read_sums(dist)
            for name in packages(dist):
                sums.setdefault(name, sha((dist / name).read_bytes()))
            for target, tmp in staged.items():
                sums[target.name] = sha(tmp.read_bytes())
            texts = dict(texts)
            texts[dist / SUMS] = sums_text(sums)
        for target, tmp in staged.items():
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.move(str(tmp), str(target))
    for path, data in texts.items():
        if not path.exists() or path.read_bytes() != data:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(data)
    if skills_tree is not None:
        plugin, sources = skills_tree
        dest = plugin / 'skills'
        with tempfile.TemporaryDirectory(dir=plugin) as temp:
            stage = Path(temp) / 'skills'
            for name, src in sources.items():
                shutil.copytree(src, stage / name, ignore=shutil.ignore_patterns('__pycache__', '.DS_Store'))
            old = Path(temp) / 'anterior'
            if dest.exists():
                dest.rename(old)
            try:
                stage.rename(dest)
            except OSError:
                if old.exists():
                    old.rename(dest)
                raise


def check_sums(dist):
    sums = read_sums(dist)
    present = packages(dist)
    missing = [n for n in present if n not in sums]
    require(not missing, f'{SUMS} sem registro de {", ".join(missing)}')
    for name, digest in sums.items():
        require((dist / name).exists(), f'{SUMS} cita {name}, que não existe')
        require(sha((dist / name).read_bytes()) == digest,
                f'{name} mudou depois de publicado ({SUMS}). Restaure o arquivo e publique uma nova versão.')


def run(action, choice=None, root=ROOT):
    build = action in ('montar', 'pacote')
    root = Path(root)
    dist = root / 'dist'
    plugin = root / 'plugin'
    ver = (root / 'VERSION').read_text().strip()
    require(re.fullmatch(r'\d+\.\d+\.\d+', ver), 'VERSION')
    header(root / 'templates/SKILL.md')
    header(plugin / 'agents/revisor.md')
    readme = (root / 'README.md').read_text(encoding='utf-8')
    cases = json.loads((root / 'tests/cenarios.json').read_bytes())
    sources, texts, versions, groups, deps, flows = {}, {}, {}, {'skills': [], 'fluxos': []}, {}, set()
    for group in ('skills', 'fluxos'):
        for folder in sorted((root / group).iterdir()):
            if not folder.is_dir():
                continue
            name = folder.name
            require(name not in sources, name)
            found = set(files(folder))
            allowed = {'SKILL.md'} | MODULE_FILES.get(name, set())
            require(found == allowed, f'{group}/{name}: arquivos não declarados {sorted(found - allowed)} '
                    f'ou ausentes {sorted(allowed - found)}')
            body = header(folder / 'SKILL.md')
            versions[name] = module_version(folder / 'SKILL.md')
            link = f'({group}/{name}/SKILL.md)'
            require(link in readme, link)
            groups[group].append(name)
            sources[name] = folder
            texts[name] = body.encode()
            deps[name] = requires(folder / 'SKILL.md')
            if group == 'fluxos':
                flows.add(name)
    for name, body in texts.items():
        cited = set(re.findall(r'\*\*([a-z0-9]+(?:-[a-z0-9]+)+)\*\*', body.decode('utf-8')))
        missing = sorted(cited - set(sources))
        require(not missing, f'{name} cita módulo inexistente: {", ".join(missing)}')
        required, optional = deps[name]
        declared = set(required) | set(optional)
        require(declared <= set(sources) - {name} and not set(required) & set(optional),
                f'{name}: dependência inválida {sorted(declared)}')
        if name in flows:
            require(cited == declared, f'{name}: declare em metadata as skills citadas '
                    f'(citadas {sorted(cited)}, declaradas {sorted(declared)})')
    for name, (required, optional) in deps.items():
        note = ''.join(f'> {label}: ' + ', '.join(f'{d} (colar/{d}.md)' for d in items) + '.\n'
                       for label, items in (('Requer', required), ('Opcional', optional)) if items)
        if note:
            texts[name] = (note + '\n').encode() + texts[name]
    if 'criar-skill' in sources:
        require((sources['criar-skill'] / 'modelo.md').read_bytes() == (root / 'templates/SKILL.md').read_bytes(),
                'skills/criar-skill/modelo.md difere de templates/SKILL.md')
    scenarios(cases, groups['skills'], groups['fluxos'])
    licenses = {'LICENSE': (root / 'LICENSE').read_bytes()}
    licenses.update({f'LICENSES/{k}': v for k, v in files(root / 'LICENSES').items()})
    require(len(licenses) == 3 and all(v.strip() for v in licenses.values()), 'LICENSE e LICENSES/ incompletos')

    if action == 'pacote':
        names = list(sources) if choice == '--all' else [choice]
        unknown = [n for n in names if n not in sources]
        require(not unknown, f'Módulo desconhecido: {", ".join(unknown)}. Opções: {", ".join(sources)}')
        archives = {}
        for name in names:
            required = deps[name][0]
            entries = {f'{n}/{f}': b for n in (name, *required) for f, b in files(sources[n]).items()}
            entries['colar.md'] = b'\n---\n\n'.join(texts[n] for n in (name, *required))
            entries.update(licenses)
            target = dist / 'individuais' / f'{name}-v{versions[name]}.zip'
            if not published(target, entries):
                archives[target] = entries
        commit(root, {}, archives, None)
        return

    writes = {}
    manifests = {}
    for manifest in (plugin / '.claude-plugin/plugin.json', root / '.claude-plugin/marketplace.json'):
        raw = manifest.read_bytes()
        data = json.loads(raw)
        entry = data if manifest.name == 'plugin.json' else data['plugins'][0]
        if manifest.name == 'marketplace.json':
            require(entry['source'] == './plugin', manifest)
        require(entry.get('license') == SPDX, f'{manifest.name}: licença diferente de {SPDX}')
        if build and entry['version'] != ver:
            entry['version'] = ver
            raw = (json.dumps(data, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
            writes[manifest] = raw
        require(entry['version'] == ver, manifest)
        manifests[manifest] = raw
    stamped = {}
    for name in ('INSTRUCOES.md', 'NUCLEO.md'):
        stamped[name] = stamp(root / name, ver, build)
        if stamped[name] != (root / name).read_bytes():
            writes[root / name] = stamped[name]
    nucleo = stamped['NUCLEO.md'].decode('utf-8')
    fresh = try_now(readme, nucleo)
    if fresh != readme:
        require(build, 'README: o texto de Experimente agora difere de NUCLEO.md')
        writes[root / 'README.md'] = fresh.encode('utf-8')
        readme = fresh
    require(len(nucleo.strip()) <= NUCLEO_MAX, f'NUCLEO.md passa de {NUCLEO_MAX} caracteres')
    install = (root / 'INSTALAR.md').read_bytes()
    require(install.strip(), 'INSTALAR.md vazio')
    same_request(readme, install.decode('utf-8'))
    hooks = json.loads((plugin / 'hooks/hooks.json').read_bytes())
    require(list(hooks['hooks']) == ['SessionStart'] and len(hooks['hooks']['SessionStart']) == 1,
            'hooks.json: só o SessionStart do guia é esperado')
    entry = hooks['hooks']['SessionStart'][0]
    require(entry.get('matcher') == HOOK_MATCHER and len(entry['hooks']) == 1, 'hooks.json: matcher ou lista')
    hook = entry['hooks'][0]
    require(hook.get('type') == 'command' and hook.get('command') == HOOK_COMMAND,
            f'Hook diferente do revisado: {hook.get("command")!r}')
    guide = stamped['INSTRUCOES.md']
    require(guide.strip(), 'Guia vazio')
    generated = {plugin / 'INSTRUCOES.md': guide,
                 root / 'extras/memoria-do-projeto/colar-nas-instrucoes.md': texts['memoria-do-projeto']}
    generated.update({plugin / name: data for name, data in licenses.items()})
    for file, data in generated.items():
        if build:
            if not file.exists() or file.read_bytes() != data:
                writes[file] = data
        else:
            require(file.exists() and file.read_bytes() == data, f'{file.relative_to(root)} desatualizado: rode montar')
    expected = {f'{n}/{p}': b for n, src in sources.items() for p, b in files(src).items()}
    dest = plugin / 'skills'
    current = files(dest) if dest.exists() else {}
    stray = sorted(set(current) - set(expected))
    require(not stray, f'plugin/skills/: arquivos fora das fontes {stray}. Mova-os antes de montar.')
    skills_changed = current != expected
    require(build or not skills_changed, 'Adaptador desatualizado')

    plugin_files = {k: v for k, v in files(plugin).items() if not k.startswith('skills/')}
    require(set(plugin_files) == PLUGIN_FILES, f'plugin/: arquivos não declarados '
            f'{sorted(set(plugin_files) - PLUGIN_FILES)} ou ausentes {sorted(PLUGIN_FILES - set(plugin_files))}')
    plugin_files.update({f'skills/{k}': v for k, v in expected.items()})
    plugin_files['INSTRUCOES.md'] = guide
    plugin_files.update(licenses)
    plugin_files['.claude-plugin/plugin.json'] = manifests[plugin / '.claude-plugin/plugin.json']

    portable = {f'{s.parent.name}/{s.name}/{p}': b for s in sources.values() for p, b in files(s).items()}
    portable.update({f'colar/{n}.md': b for n, b in texts.items()})
    head, rest = readme.split(TRY_NOW, 1)
    portable['LEIAME.md'] = (head + TRY_NOW + rest.split('\n## ', 1)[0].rstrip('\n') + '\n\n'
        '## Instalar\n\nPara o método valer sempre, entregue esta pasta ou o zip à sua IA e peça: '
        '“Instale o Método IA seguindo o INSTALAR.md.” Ela identifica o ambiente e indica o que fazer.\n\n'
        'Em colar/ escolha apenas o módulo necessário. '
        'Para agentes compatíveis, use skills/ e fluxos/. Não envie dados privados. '
        'O utilitário de organização é opcional e exige leitura prévia de USO.md.\n').encode()
    portable.update({'INSTRUCOES.md': guide, 'AGENTS.md': guide, 'NUCLEO.md': stamped['NUCLEO.md'],
                     'INSTALAR.md': install})
    portable.update(licenses)

    current_packages = [f'dist/metodo-ia-universal-v{ver}.zip', f'dist/metodo-ia-v{ver}.plugin']
    for link in current_packages:
        require(f'({link})' in readme, f'README sem o link para {link}')
    for link in re.findall(r'\]\(([^)#]+)\)', readme):
        require('://' in link or (root / link).exists() or (build and link in current_packages), link)

    archives = {}
    for target, entries in ((dist / f'metodo-ia-universal-v{ver}.zip', portable),
                            (dist / f'metodo-ia-v{ver}.plugin', plugin_files)):
        if build:
            if not published(target, entries):
                archives[target] = entries
        else:
            require(target.exists(), f'{target.name} não foi montado')
            published(target, entries)
    if build:
        check_sums_before = read_sums(dist)
        for name, digest in check_sums_before.items():
            require((dist / name).exists() and sha((dist / name).read_bytes()) == digest,
                    f'{name} mudou depois de publicado ({SUMS}). Restaure o arquivo e publique uma nova versão.')
        commit(root, writes, archives, (plugin, sources) if skills_changed else None, record=True)
    check_sums(dist)
    print(f'{len(sources)} módulos, cabeçalhos, catálogo, adaptador e pacotes OK')


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('acao', choices=['montar', 'validar', 'pacote'])
    cli.add_argument('nome', nargs='?')
    cli.add_argument('--all', action='store_true')
    args = cli.parse_args()
    if args.acao == 'pacote' and not (args.nome or args.all):
        cli.error('Indique um nome ou --all')
    run(args.acao, '--all' if args.all else args.nome)
