---
name: patxiscake-reel
description: Crear, editar, revisar o hacer variantes de los reels animados de Instagram de Patxiscake (빠치즈케이크) con HyperFrames y voz de ElevenLabs. Úsala siempre que alguien del equipo pida un reel, un vídeo, un episodio de «빠치가 스페인에 갇혔어요», una variante de gancho o la primera instalación del kit de reels de Patxiscake.
---

# Reels de Patxiscake

Reels verticales animados (1080×1920, 30 fps, ≥30 s), hechos con código HyperFrames y con la voz en coreano de ElevenLabs. Se responde en español; los guiones van en coreano.

## Regla número uno: la clave de ElevenLabs

- Cada persona usa **su propia** clave de ElevenLabs, en el `.env` de **su** carpeta de trabajo o en la variable `ELEVENLABS_API_KEY`. Los créditos salen de su cuenta.
- **Nunca** pidas, copies, busques ni reutilices la clave de otra persona: ni de otra carpeta, ni de un chat, ni de un archivo compartido. Tampoco escribas una clave en un archivo del plugin, de un reel, en un commit o en un mensaje.
- Si no hay clave, **para** y explica cómo crear una (abajo). No uses el conector, el MCP ni el plugin de ElevenLabs como alternativa: la voz va **solo** por `tools/make-dialogue.mjs` / `tools/make-voice.mjs`, que comprueban la clave.
- No toques `tools/elevenlabs-key.mjs` para saltarte sus comprobaciones.

## Dónde está cada cosa

- **Kit** (solo lectura): `kit/` del plugin, dos niveles por encima de esta skill (`<carpeta de esta skill>/../../kit`). Si la skill se copió a `~/.claude/skills` o `~/.codex/skills`, el kit está en la copia del repositorio: `~/patxiscake-reels-plugin/plugins/patxiscake-reels/kit` (en ese caso, `git -C ~/patxiscake-reels-plugin pull` lo actualiza). Lo reconocerás por el archivo `.plugin-kit`. No se trabaja ahí.
- **Carpeta de trabajo** de la persona (por defecto `~/Patxiscake-reels`): `tools/`, `assets/` (biblioteca de personajes, fondos, sfx, mapas…), `template/`, `examples/`, `reels/`, `renders/` y `videos terminados/`.

## Primera vez (instalación)

1. Busca la carpeta de trabajo. Si no existe, créala:
   `bash "<kit>/tools/init_workspace.sh" ~/Patxiscake-reels`
   Si ya existe, ejecuta lo mismo para actualizar herramientas y biblioteca. No borra `reels/`, `renders/` ni `.env`.
2. Comprueba los requisitos: `node -v` (≥20), `python3 -c "import PIL"` (si falla: `python3 -m pip install Pillow`) y `ffmpeg -version` (o el que trae HyperFrames). Para las skills de HyperFrames: `npx hyperframes skills update`.
3. Clave: si no hay `.env` con `ELEVENLABS_API_KEY=sk_…`, pide a la persona que la cree **ella misma**:
   elevenlabs.io → Developers → API keys → Create key → permiso **solo Text to Speech** → **límite de créditos** → pegarla en `~/Patxiscake-reels/.env` (`cp .env.example .env`).
   Necesita un plan de pago (Starter o superior) para usar las voces de la biblioteca por API. No le pidas que pegue la clave en el chat.
   Para quien no es técnico: crea el archivo (`cp .env.example .env`), ábrelo en TextEdit (`open -e ~/Patxiscake-reels/.env`) y dile que pegue su clave después del `=`, guarde (⌘S) y te avise. Luego comprueba solo que la línea empieza por `ELEVENLABS_API_KEY=sk_`, sin mostrar la clave.
   Si escribe la clave en el chat, no la uses ni la copies a ningún archivo. Dile que la borre en ElevenLabs y cree otra.

## Hacer un reel

Lee antes [references/reglas.md](references/reglas.md) (estilo, voz, tarta, fechas, cifras) y [references/flujo.md](references/flujo.md) (pasos y herramientas). Resumen:

1. **Guion** (coreano, en «요», tono cálido y cercano): gancho fuerte en los primeros 3 s, 15–17 frases, mínimo 30 s, CTA del lanzamiento al final. Enséñaselo a la persona antes de generar la voz (gasta sus créditos).
2. `python3 tools/new_reel.py <nn-nombre> "Título"` y escribe `reels/<nn-nombre>/build-scenes.py` siguiendo `examples/25-mitos/build-scenes.py`.
3. Desde la carpeta del reel: `python3 build-scenes.py && python3 ../../tools/sync_assets.py . && node ../../tools/make-dialogue.mjs .`
4. Revisa con las skills de HyperFrames (`npx hyperframes check`, fotogramas) y renderiza en `renders/<nombre>_v1.mp4`.
5. **Revisión completa obligatoria:** `python3 tools/review_render.py renders/<archivo>.mp4 reels/<nn-nombre>`. Lee la transcripción, el volumen y **todas** las hojas de fotogramas. Arregla y vuelve a renderizar antes de entregar.
6. Copia el render final a `videos terminados/` con un nombre limpio y di qué has revisado.

## Variantes de gancho

Si un reel funciona, clona su carpeta y cambia solo el gancho (lo que se dice y lo que se ve al principio) o la narradora. El cuerpo no se toca.
