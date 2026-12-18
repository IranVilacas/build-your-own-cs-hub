#!/bin/sh
# Teste estrutural inicial do build-your-own/db.
# Substitua/estenda conforme a implementacao crescer (testes reais do nucleo).
set -eu
cd "$(dirname "$0")"
test -f README.md
test -f Makefile
echo "ok: estrutura de db presente (placeholder - adicione testes reais)"
