"""Monta e valida a coleção a partir de fontes portáteis."""
import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import yaml

ROOT = Path(__file__).resolve().parents[1]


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
    if p.name == 'SKILL.md' and p.parent.name != 'templates':
        require(data['name'] == p.parent.name and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', data['name']), p)
    return body.strip() + '\n'


NUCLEO_MAX = 1500


def stamp(path, ver, build):
    raw = path.read_text(encoding='utf-8')
    new = re.sub(r'^> Versão \d+\.\d+\.\d+ ', f'> Versão {ver} ', raw, count=1, flags=re.M)
    if build and new != raw:
        path.write_text(new, encoding='utf-8', newline='\n')
    require(f'> Versão {ver} ' in path.read_text(encoding='utf-8'), f'{path.name}: versão diferente de VERSION')


def archive(target, entries, build):
    if build:
        target.parent.mkdir(exist_ok=True, parents=True)
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as tmp:
            with ZipFile(tmp, 'w') as z:
                for name, data in sorted(entries.items()):
                    z.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
        Path(tmp.name).replace(target)
    with ZipFile(target) as z:
        require(len(z.namelist()) == len(entries) and
                {n: z.read(n) for n in z.namelist()} == entries, target)


def run(action, choice=None):
    build = action == 'montar'
    dist = ROOT / 'dist'
    plugin = ROOT / 'plugin'
    ver = (ROOT / 'VERSION').read_text().strip()
    require(re.fullmatch(r'\d+\.\d+\.\d+', ver), 'VERSION')
    for manifest in (plugin / '.claude-plugin/plugin.json', ROOT / '.claude-plugin/marketplace.json'):
        data = json.loads(manifest.read_bytes())
        entry = data if manifest.name == 'plugin.json' else data['plugins'][0]
        if manifest.name == 'marketplace.json':
            require(entry['source'] == './plugin', manifest)
        if build and entry['version'] != ver:
            entry['version'] = ver
            manifest.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n',
                                encoding='utf-8', newline='\n')
        require(entry['version'] == ver, manifest)
    header(ROOT / 'templates/SKILL.md')
    header(plugin / 'agents/revisor.md')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    cases = json.loads((ROOT / 'tests/cenarios.json').read_bytes())
    sources, texts, versions = {}, {}, {}
    for group in ('skills', 'fluxos'):
        for folder in sorted((ROOT / group).iterdir()):
            if not folder.is_dir():
                continue
            name = folder.name
            require(name not in sources, name)
            body = header(folder / 'SKILL.md')
            version = re.search(r'^> Versão (\d+\.\d+(?:\.\d+)?) ', body, re.M)
            require(version, folder)
            versions[name] = version[1]
            link = f'({group}/{name}/SKILL.md)'
            require(link in readme, link)
            if group == 'skills':
                require(all(len(cases[name][key]) >= 2 for key in ('sim', 'nao')), name)
            sources[name] = folder
            texts[name] = body.encode()
    if action == 'pacote':
        for name in sources if choice == '--all' else [choice]:
            src = sources[name]
            entries = {f'{name}/{f}': b for f, b in files(src).items()}
            entries['colar.md'] = texts[name]
            entries['LICENSE'] = (ROOT / 'LICENSE').read_bytes()
            archive(dist / 'individuais' / f'{name}-v{versions[name]}.zip', entries, True)
        return
    for name in ('INSTRUCOES.md', 'NUCLEO.md'):
        stamp(ROOT / name, ver, build)
    nucleo = (ROOT / 'NUCLEO.md').read_text(encoding='utf-8')
    require(len(nucleo.strip()) <= NUCLEO_MAX, f'NUCLEO.md passa de {NUCLEO_MAX} caracteres')
    install = (ROOT / 'INSTALAR.md').read_bytes()
    require(install.strip(), 'INSTALAR.md vazio')
    hooks = json.loads((plugin / 'hooks/hooks.json').read_bytes())
    command = hooks['hooks']['SessionStart'][0]['hooks'][0]['command']
    require('${CLAUDE_PLUGIN_ROOT}/INSTRUCOES.md' in command, 'Hook não carrega o guia')
    guide = (ROOT / 'INSTRUCOES.md').read_bytes()
    require(guide.strip(), 'Guia vazio')
    generated = {'plugin/INSTRUCOES.md': guide,
                 'extras/memoria-do-projeto/colar-nas-instrucoes.md': texts['memoria-do-projeto']}
    for file, data in generated.items():
        if build:
            (ROOT / file).write_bytes(data)
        require((ROOT / file).read_bytes() == data, file)
    dest = plugin / 'skills'
    if build:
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
    expected = {f'{n}/{p}': b for n, src in sources.items() for p, b in files(src).items()}
    require(files(dest) == expected, 'Adaptador desatualizado')
    portable = {f'{s.parent.name}/{s.name}/{p}': b for s in sources.values() for p,b in files(s).items()}
    portable.update({f'colar/{n}.md': b for n,b in texts.items()})
    portable['LEIAME.md'] = (readme.split('## Comece')[0] +
        '## Primeiro passo\n\nEntregue esta pasta ou o zip à sua IA e peça: '
        '“Instale o Método IA seguindo o INSTALAR.md.” Ela identifica o ambiente e indica o que fazer.\n\n'
        '## Uso sem instalação\n\nCole INSTRUCOES.md e seu pedido. Se o campo de instruções for curto, use NUCLEO.md. '
        'Em colar/ escolha apenas o módulo necessário. '
        'Para agentes compatíveis, use skills/ e fluxos/. Não envie dados privados. '
        'O utilitário de organização é opcional e exige leitura prévia de USO.md.\n').encode()
    portable.update({'INSTRUCOES.md': guide, 'AGENTS.md': guide, 'NUCLEO.md': (ROOT / 'NUCLEO.md').read_bytes(),
                     'INSTALAR.md': install, 'LICENSE': (ROOT / 'LICENSE').read_bytes()})
    archive(dist / f'metodo-ia-universal-v{ver}.zip', portable, build)
    archive(dist / f'metodo-ia-v{ver}.plugin', files(plugin), build)
    for filename in (f'metodo-ia-universal-v{ver}.zip', f'metodo-ia-v{ver}.plugin'):
        require(f'(dist/{filename})' in readme, filename)
    for link in re.findall(r'\]\(([^)#]+)\)', readme):
        require('://' in link or (ROOT / link).exists(), link)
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
