#!/usr/bin/env bash
# Crea (o actualiza) TU carpeta de trabajo de Patxiscake Reels a partir del kit del plugin.
# Uso:  bash <plugin>/kit/tools/init_workspace.sh [carpeta]      (por defecto ~/Patxiscake-reels)
#
# - Copia herramientas, biblioteca de recursos, plantilla, ejemplos y guía de estilo.
# - NUNCA copia ni crea claves: el .env lo creas tú con TU clave de ElevenLabs.
# - Si la carpeta ya existe, actualiza tools/, template/, examples/ y assets/ sin tocar reels/, renders/ ni .env.
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-$HOME/Patxiscake-reels}"
mkdir -p "$DEST"
DEST="$(cd "$DEST" && pwd)"

case "$DEST/" in
  "$KIT"/*) echo "✗ La carpeta de trabajo no puede estar dentro del plugin."; exit 1 ;;
esac

rsync -a --exclude .plugin-kit --exclude .DS_Store \
  "$KIT/tools" "$KIT/template" "$KIT/examples" "$KIT/assets" "$KIT/docs" \
  "$KIT/STYLE.md" "$KIT/INVENTARIO-sprites.md" "$KIT/PROMPT-sprite-sheets.md" "$KIT/PROMPT-mascota.md" \
  "$DEST/"
mkdir -p "$DEST/reels" "$DEST/renders" "$DEST/videos terminados"

# .gitignore: la clave y los pesados nunca se suben
cat > "$DEST/.gitignore" <<'EOF'
.env
.env.*
!.env.example
renders/
videos terminados/
reels/*/.hyperframes/
reels/*/voice/lines/
node_modules/
.DS_Store
EOF

cat > "$DEST/.env.example" <<'EOF'
# Copia este archivo como .env y pega TU clave de ElevenLabs (elevenlabs.io → Developers → API keys).
# Permisos: solo Text to Speech. Pon un límite de créditos. No la compartas con nadie.
ELEVENLABS_API_KEY=
EOF

echo "✓ Carpeta de trabajo lista: $DEST"
if [ -f "$DEST/.env" ] && grep -Eq '^\s*ELEVENLABS_API_KEY\s*=\s*"?sk_' "$DEST/.env"; then
  echo "✓ Ya tienes .env con tu clave."
else
  echo "→ Falta tu clave: cp \"$DEST/.env.example\" \"$DEST/.env\" y pega TU clave de ElevenLabs."
fi
