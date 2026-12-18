#!/bin/sh
# Teste estrutural inicial do build-your-own/blockchain.
# Substitua/estenda conforme a implementacao crescer (testes reais do nucleo).
set -eu
cd "$(dirname "$0")"
test -f README.md
test -f Makefile
echo "ok: estrutura de blockchain presente (placeholder - adicione testes reais)"
