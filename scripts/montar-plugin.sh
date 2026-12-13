#!/usr/bin/env bash
# Monta o plugin metodo-ia a partir da fonte oficial.
# Uso: ./scripts/montar-plugin.sh   →  dist/metodo-ia/ (pasta) e dist/metodo-ia-v<versao>.plugin
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS=(entender-antes-de-fazer pesquisar-referencias projeto-sdd organizar-computador memoria-do-projeto revisar-entrega licoes-aprendidas criar-skill)
VERSAO="$(python3 -c "import json;print(json.load(open('$RAIZ/plugin/.claude-plugin/plugin.json'))['version'])")"
DEST="$RAIZ/dist/metodo-ia"

rm -rf "$DEST"
mkdir -p "$DEST/skills"

# Partes próprias do plugin: manifesto, comandos, agente e README
cp -r "$RAIZ/plugin/.claude-plugin" "$RAIZ/plugin/agents" "$RAIZ/plugin/README.md" "$DEST/"
cp -r "$RAIZ/plugin/skills/." "$DEST/skills/"

# Skills principais, copiadas da fonte oficial
for s in "${SKILLS[@]}"; do
  cp -r "$RAIZ/skills/$s" "$DEST/skills/"
done

rm -f "$RAIZ/dist/metodo-ia-v$VERSAO.plugin"
(cd "$DEST" && zip -qr "$RAIZ/dist/metodo-ia-v$VERSAO.plugin" . -x "*.DS_Store")
echo "Plugin montado: dist/metodo-ia/ e dist/metodo-ia-v$VERSAO.plugin"
