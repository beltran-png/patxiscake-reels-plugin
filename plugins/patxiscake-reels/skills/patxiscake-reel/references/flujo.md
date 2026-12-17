# Flujo y herramientas

Todo se ejecuta en la carpeta de trabajo de la persona (por defecto `~/Patxiscake-reels`), nunca dentro del plugin.

## Estructura de un reel (`reels/<nn-nombre>/`)
- `build-scenes.py`: el guion (`make_cues`) y las escenas (`S["escena"] = dict(css, body, js)`), con las piezas de `tools/reel_kit.py`.
- `voice/cues.json`: lo genera `make_cues`. Contiene las frases (`text` = subtítulo con `*palabra clave*`, `say` = lo que se lee), los sfx de cada frase y los ajustes de voz.
- `compositions/*.html`: una por escena, más `stage.html` y `captions.html`. Las genera `build-scenes.py`.
- `index.html`: el montaje. Los tiempos los escribe `make-dialogue.mjs`.
- `assets/`: solo lo que usa este reel (lo copia `sync_assets.py`), más `voice/voice.mp3`.

## Pasos
```bash
cd ~/Patxiscake-reels
python3 tools/new_reel.py 28-mi-reel "Título"
cd reels/28-mi-reel
# escribe build-scenes.py
python3 build-scenes.py                      # escenas + cues.json
python3 ../../tools/sync_assets.py .         # copia sprites, fondos y sfx usados
node ../../tools/make-dialogue.mjs .         # voz (TU clave) + tiempos de escenas, subtítulos y sfx
npx --yes hyperframes@0.10.34 check
npx --yes hyperframes@0.10.34 render -o ../../renders/reel28-mi-reel_v1.mp4
cd ../.. && python3 tools/review_render.py renders/reel28-mi-reel_v1.mp4 reels/28-mi-reel
```
- Si las skills de HyperFrames están instaladas, ejecuta su CLI tal como indican (su lanzador) en lugar de `npx` directo.
- `make-dialogue.mjs` guarda cada toma en `voice/lines/`. Si no cambian el texto, la voz ni los ajustes, la reutiliza y **no gasta créditos**. Cambiar una frase en una toma única regenera la toma entera.
- Después de cambiar escenas sin tocar el texto: `python3 build-scenes.py && python3 ../../tools/sync_assets.py . && node ../../tools/make-dialogue.mjs .` (sin gasto).

## Piezas de `reel_kit.py`
- HTML: `BG(nombre, velo)`, `img(id, "sprites/x.png", x, y, ancho)`, `ch(id, x, y, [P("idle", alto), C("talk", alto), F("marc", "bust-talk", alto)])` (personaje con poses; el contenedor marca los pies), `stk(id, color, texto, x, y, fs)` (pegatina: colores `w`, `m`, `p`, `y`, `o`, `b`), `bub` (bocadillo), `big` (texto grande), `stamp` (sello), `O`/`X`, `crown`, `rays`, `whole_cake`, `calendar`, `flag`, `clock_svg`, `star`, `gift`, `moon`, `note`.
- JS dentro de cada escena: `T.cNN` = inicio de la frase cNN dentro de la escena y `D` = duración de la escena; `pop`, `out`, `punch`, `loop`, `sway`, `shake`, `stampIn` y la línea de tiempo `tl` (GSAP).
- `cta_scene("c14", "c15")`: escena final estándar con la fecha y el enlace de la bio.
- Ejemplos completos: `examples/25-mitos` (narrado, 4 puntos), `examples/26-seul-vs-original`, `examples/24-palabras-bilbao` y `examples/27-pachi-atrapado-ep2` (diálogo con varias voces y escenas escritas a mano).

## Biblioteca (`assets/`)
- `sprites/`: personajes y poses (`patxi-*`, `marc-*`, `yuki-*`, `rafa-*`, `cake-*` = mascota, `cookie-*`), atrezo `prop-*` y pegatinas. Las sprite sheets originales y los recortes están en `sprites/cut/`; el catálogo, en `sprites/sprites.json`.
- `bg/` (fondos 9:16 listos) y `backgrounds/` (originales), `maps/`, `photos/`, `characters/`, `sfx/`, `fonts/`, `music/` (solo para la serie).
- Para crear recursos nuevos: `PROMPT-sprite-sheets.md` + `python3 tools/cut_sheets.py <hoja>`. Los recursos nuevos se guardan en `assets/` para reutilizarlos.

## Voz
- `make_cues(...)` ya pone la narradora Aria con una sola toma y el ritmo del equipo. `stability` y `style` se ajustan por reel.
- Diálogo: escribe `voice/cues.json` con `speakers` (una voz por personaje), `"runs": true` y `who` en cada frase.
- Si ElevenLabs devuelve 401/403: la clave no es válida o le falta el permiso Text to Speech. Si devuelve 402 o un error de cuota, la persona no tiene créditos o su plan no permite voces de la biblioteca. En los tres casos, que lo arregle en **su** cuenta.
