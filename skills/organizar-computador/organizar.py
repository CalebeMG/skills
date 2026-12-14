"""Organização local de arquivos regulares. Python 3.10+, apenas biblioteca padrão."""
import argparse
import hashlib
import json
import os
import sqlite3
import stat
from pathlib import Path


def check(condition, message):
    if not condition:
        raise ValueError(message)


def path(root, name):
    rel = Path(name)
    check(rel.parts and not rel.anchor and '..' not in rel.parts, name)
    current = root
    for i, part in enumerate(rel.parts, 1):
        check(part.casefold() not in {'.git', '_registro-organizacao'} and ':' not in part, part)
        current /= part
        check(not current.is_symlink() and current.resolve() == current, str(current))
        if i < len(rel.parts):
            check(not current.exists() or current.is_dir(), f'Pasta ancestral não é pasta: {current}')
    return current


def identity(file):
    info = file.stat()
    check(stat.S_ISREG(info.st_mode), str(file))
    digest = hashlib.sha256()
    with file.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, digest.hexdigest()]


def plan(root, pairs):
    rows, used = [], set()
    for i, item in enumerate(pairs, 1):
        a, b = (path(root, item[key]) for key in ('origem', 'destino'))
        check(a.stat().st_nlink == 1 and not b.exists(), 'Colisão ou origem com múltiplos vínculos')
        check(not {a, b} & used and not any(a in p.parents or b in p.parents or
              p in a.parents or p in b.parents for p in used), 'Caminhos sobrepostos')
        check(a not in b.parents, str(b))
        used.update((a, b))
        rows.append(dict(id=i, origem=str(a.relative_to(root)), destino=str(b.relative_to(root)),
                         classe=item['classe'], identidade=identity(a), estado='pendente'))
    check(rows, 'Plano vazio')
    return dict(raiz=str(root), itens=rows)


def execute(root, data, db, undo=False, limit=50):
    check(data['raiz'] == str(root) and limit > 0, 'Raiz ou lote inválido')
    db.execute('CREATE TABLE IF NOT EXISTS log(id INTEGER, estado TEXT, hora DEFAULT CURRENT_TIMESTAMP)')
    batch = []
    for row in (reversed(data['itens']) if undo else data['itens']):
        record = db.execute('SELECT estado FROM log WHERE id=? ORDER BY rowid DESC LIMIT 1',
                            (row['id'],)).fetchone()
        status = record[0] if record else 'pendente'
        if status == 'desfeito' or (undo and status == 'pendente') or (not undo and status == 'concluído'):
            continue
        check(undo or status != 'revertendo', 'Conclua a reversão')
        batch.append((row, status))
        if len(batch) == limit:
            break
    for row, _ in batch:  # confere as pastas de todo o lote antes do primeiro registro
        path(root, row['origem'])
        path(root, row['destino'])
    for row, status in batch:
        num = row['id']
        a, b = path(root, row['origem']), path(root, row['destino'])
        if undo:
            a, b = b, a
        for f in (a, b):
            if f.exists():
                check(identity(f) == row['identidade'], f'Arquivo diferente: {f}')
        check(a.exists() or b.exists(), 'Arquivo ausente')
        if status in ('pendente', 'concluído'):
            check(a.exists() and not b.exists(), f'Conflito: {a} ou {b}')
        if a.exists() and b.exists():
            check(a.samefile(b), 'Conflito na recuperação')
        with db:
            db.execute('INSERT INTO log(id,estado) VALUES (?,?)',
                       (num, 'revertendo' if undo else 'movendo'))
        if not b.exists():
            b.parent.mkdir(parents=True, exist_ok=True)
            if os.name == 'nt':
                # No Windows, rename falha se o destino existe. Em POSIX pode sobrescrever.
                os.rename(a, b)
            else:
                os.link(a, b)
        if a.exists():
            check(a.samefile(b) and identity(b) == row['identidade'], 'Interrompido por alteração')
            a.unlink()  # remove só o nome antigo do mesmo arquivo já vinculado
        check(not a.exists() and identity(b) == row['identidade'], 'Falha na conferência')
        with db:
            db.execute('INSERT INTO log(id,estado) VALUES (?,?)',
                       (num, 'desfeito' if undo else 'concluído'))
        print(num, a, '->', b)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('acao', choices=['simular', 'mover', 'desfazer', 'estado'])
    parser.add_argument('raiz', type=Path)
    parser.add_argument('arquivo', type=Path)
    parser.add_argument('--aprovar')
    parser.add_argument('--lote', type=int, default=50)
    args = parser.parse_args()
    root = args.raiz.resolve(strict=True)
    raw = args.arquivo.read_bytes()
    data = json.loads(raw)
    if args.acao == 'simular':
        result = json.dumps(plan(root, data), ensure_ascii=False, indent=2).encode()
        output = args.arquivo.with_suffix('.plano.json')
        with output.open('xb') as file:
            file.write(result)
        print(output, hashlib.sha256(result).hexdigest())
        return
    key = hashlib.sha256(raw).hexdigest()
    folder = root / '_registro-organizacao'
    check(not folder.is_symlink() and folder.resolve() == folder, 'Registro inválido')
    log = folder / (key + '.sqlite')
    check(not log.is_symlink() and log.resolve() == log, 'Log inválido')
    check(args.acao == 'mover' or log.is_file(), 'Log ausente')
    if args.acao != 'estado':
        check(args.aprovar == key, 'Confira o plano e informe o SHA-256 aprovado')
    folder.mkdir(exist_ok=True)
    db = sqlite3.connect(log)
    try:
        if args.acao == 'estado':
            for entry in db.execute('SELECT * FROM log ORDER BY rowid'):
                print(*entry)
        else:
            execute(root, data, db, args.acao == 'desfazer', args.lote)
    finally:
        db.close()


if __name__ == '__main__':
    main()
