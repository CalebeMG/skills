#!/usr/bin/env bash
set -euo pipefail
# A versão é obtida da fonte. Argumentos de versão antigos são ignorados.
exec python3 "$(dirname "$0")/colecao.py" pacote memoria-do-projeto
