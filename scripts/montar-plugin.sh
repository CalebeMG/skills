#!/usr/bin/env bash
# Atualiza o plugin metodo-ia a partir da fonte oficial (skills/) e gera o pacote .plugin.
# A pasta plugin/ fica completa no repositório, para instalar direto pelo marketplace do GitHub.
# Uso: ./scripts/montar-plugin.sh   →  plugin/ atualizado e dist/metodo-ia-v<versao>.plugin
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS=(entender-antes-de-fazer pesquisar-referencias projeto-sdd organizar-computador memoria-do-projeto revisar-entrega licoes-aprendidas criar-skill)
VERSAO="$(python3 -c "import json;print(json.load(open('$RAIZ/plugin/.claude-plugin/plugin.json'))['version'])")"

# Copia as skills principais para dentro do plugin (os comandos próprios do plugin ficam intactos)
for s in "${SKILLS[@]}"; do
  rm -rf "$RAIZ/plugin/skills/$s"
  cp -r "$RAIZ/skills/$s" "$RAIZ/plugin/skills/"
done

mkdir -p "$RAIZ/dist"
rm -f "$RAIZ/dist/metodo-ia-v$VERSAO.plugin"
(cd "$RAIZ/plugin" && zip -qr "$RAIZ/dist/metodo-ia-v$VERSAO.plugin" . -x "*.DS_Store")
echo "Plugin atualizado em plugin/ e pacote em dist/metodo-ia-v$VERSAO.plugin"
