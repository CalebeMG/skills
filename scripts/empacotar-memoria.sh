#!/usr/bin/env bash
# Gera o pacote para distribuir a skill memoria-do-projeto.
# Uso: ./scripts/empacotar-memoria.sh 1.0   →  dist/memoria-do-projeto-v1.0.zip
set -euo pipefail

VERSAO="${1:?Informe a versão, ex.: 1.0}"
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
NOME="memoria-do-projeto-v${VERSAO}"
TMP="$(mktemp -d)"
PKG="$TMP/$NOME"

mkdir -p "$PKG/skill" "$RAIZ/dist"
cp -r "$RAIZ/skills/memoria-do-projeto" "$PKG/skill/"
cp "$RAIZ/extras/memoria-do-projeto/LEIAME.md" "$RAIZ/extras/memoria-do-projeto/colar-nas-instrucoes.md" "$PKG/"
(cd "$RAIZ/skills" && zip -qr "$PKG/memoria-do-projeto-claude.zip" memoria-do-projeto)

rm -f "$RAIZ/dist/$NOME.zip"
(cd "$TMP" && zip -qr "$RAIZ/dist/$NOME.zip" "$NOME")
rm -rf "$TMP"
echo "Pacote gerado: dist/$NOME.zip"
