# Patxiscake Reels: plugin para Claude Code y Codex

Crea los reels animados de Patxiscake (HyperFrames y voz en coreano de ElevenLabs) con la guía de estilo, los personajes y las herramientas del equipo.

## ⚠️ Clave de ElevenLabs: cada uno usa la SUYA
- El plugin **no lleva ninguna clave**. Cada persona crea la suya y la voz se cobra en **su** cuenta.
- En elevenlabs.io → Developers → API keys → Create key: activa **solo Text to Speech** y pon un **límite de créditos**.
- Pégala en el `.env` de **tu** carpeta de trabajo (`~/Patxiscake-reels/.env`): `ELEVENLABS_API_KEY=tu_clave`.
- Nunca la pegues en un chat, en un commit ni en este repositorio. Las herramientas se niegan a funcionar sin clave propia o con una clave personal bloqueada.
- Para usar las voces de la biblioteca (Aria y compañía) por API hace falta un plan de pago de ElevenLabs.

## Instalar

**Requisitos:** Node 20+, Python 3 con Pillow (`python3 -m pip install Pillow`), ffmpeg y las skills de HyperFrames (`npx hyperframes skills update`).

### Claude Code
```bash
claude plugin marketplace add <URL-del-repo-o-ruta-a-esta-carpeta>
```
```bash
claude plugin install patxiscake-reels@patxiscake
```
(O dentro de Claude Code: `/plugin marketplace add …` y `/plugin install patxiscake-reels@patxiscake`.)

### Codex
```bash
codex plugin marketplace add <URL-del-repo-o-ruta-a-esta-carpeta>
```
Después, instala «Patxiscake Reels» desde el directorio de plugins de Codex (`/plugins`).

### Primera vez
Pide a Claude o a Codex: «Prepara mi carpeta de reels de Patxiscake». Esto ejecuta `kit/tools/init_workspace.sh`, que crea `~/Patxiscake-reels` y comprueba los requisitos. Después, crea tu `.env` con tu clave.

## Usar
- «Haz un reel de Patxiscake sobre …»
- «Haz el EP.3 de Patxi atrapado: 40 comentarios y 25 seguidores nuevos»
- «Haz 5 variantes del gancho del reel 25»

## Para quien mantiene el plugin
- Antes de compartir o subir: `bash scripts/check-secrets.sh`. Comprueba que no haya `.env`, claves, tomas de voz ni archivos de más de 95 MB.
- En un repositorio git: `bash scripts/install-hooks.sh` hace que esa comprobación se ejecute antes de cada commit.
- Al actualizar la biblioteca o las herramientas, sube `version` en los dos `plugin.json` y en `.claude-plugin/marketplace.json`.
