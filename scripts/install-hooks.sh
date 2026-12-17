#!/usr/bin/env bash
# Activa la comprobación de claves antes de cada commit en este repositorio.
set -e
cd "$(dirname "$0")/.."
git config core.hooksPath .githooks
echo "✓ Hook activado: cada commit pasa scripts/check-secrets.sh"
