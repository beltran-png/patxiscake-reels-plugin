#!/usr/bin/env bash
# Comprueba que el plugin NO lleva ninguna clave antes de compartirlo o subirlo.
# Uso:  bash scripts/check-secrets.sh        (sale con error si encuentra algo)
# También se ejecuta solo antes de cada commit (scripts/install-hooks.sh).
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
bad=0

# 1. Archivos .env (salvo .env.example) en cualquier sitio
envs=$(find . -path ./.git -prune -o \( -name ".env" -o -name ".env.*" \) ! -name ".env.example" -print)
if [ -n "$envs" ]; then echo "✗ Hay archivos .env dentro del plugin:"; echo "$envs"; bad=1; fi

# 2. Claves con formato ElevenLabs (sk_ + 48 hex) u otras claves típicas en archivos de texto
hits=$(grep -rIlE "sk_[0-9a-f]{40,}|xi-api-key\"?\s*[:=]\s*\"[A-Za-z0-9_]{20,}|ELEVENLABS_API_KEY\s*=\s*\"?[A-Za-z0-9_]{20,}" \
  --exclude-dir=.git --exclude=check-secrets.sh . 2>/dev/null)
if [ -n "$hits" ]; then echo "✗ Posible clave en:"; echo "$hits"; bad=1; fi

# 3. Tomas de voz cacheadas (no deben viajar: se generan con la clave de cada uno)
lines=$(find . -path ./.git -prune -o -path "*/voice/lines/*" -print | head -5)
if [ -n "$lines" ]; then echo "✗ Hay tomas de voz en voice/lines/ (bórralas del plugin):"; echo "$lines"; bad=1; fi

# 4. Archivos de más de 95 MB (GitHub no los acepta)
big=$(find . -path ./.git -prune -o -type f -size +95M -print)
if [ -n "$big" ]; then echo "✗ Archivos demasiado grandes:"; echo "$big"; bad=1; fi

if [ $bad -eq 0 ]; then echo "✓ Sin claves ni .env: el plugin se puede compartir."; fi
exit $bad
