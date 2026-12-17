# Sprite sheets del universo Patxiscake (v2)

Siguiendo el consejo de Luis: el universo se dibuja **una vez**, como los assets de un videojuego 2D, y Claude monta los reels con código (HyperFrames). Este documento tiene el **prompt maestro** y **26 hojas** numeradas por prioridad, con su cuadrícula, el nombre del archivo y el de cada sprite. El inventario y el porqué de cada hoja están en `INVENTARIO-sprites.md`.

La comida **no se dibuja**: la tarta y las porciones son siempre la foto real recortada (`assets/refs/cut/`). Donde una pose lleva comida, la mano sostiene un plato, una cuchara o un molde **vacíos**, y el código pone la foto encima. La única tarta dibujada es la mascota.

La fuente de verdad de las hojas es `assets/sprites/sheets.json`. La sección «Hojas» de abajo se genera con `python3 tools/sheets_doc.py`, y el recortador (`tools/cut_sheets.py`) usa el mismo JSON para nombrar cada sprite. Para cambiar una hoja, edita el JSON y regenera; no edites la sección a mano.

---

## Cómo generarlas

### Con ChatGPT gratis (pocas imágenes y pocos adjuntos al día)
1. **Una hoja = un mensaje.** En un chat nuevo, pega el **prompt maestro y la hoja en el mismo mensaje**, con sus adjuntos. En el mismo chat, las hojas siguientes van solas: los adjuntos y el maestro ya están en contexto.
2. **Un chat por familia** (columna «Chat» de la tabla: `patxi`, `mascota`, `equipo`, `atrezo`, `fondos`, `marc`, `yuki`, `rafa`). Así cada adjunto se sube una sola vez y el estilo se mantiene de un día para otro.
3. **Adjuntos:** cada hoja indica cuáles y en qué orden. El primero es imprescindible (identidad); el segundo, si el plan te deja. Cuando ya existe una hoja aprobada de la misma familia (por ejemplo `patxi-a.png`), se adjunta como modelo: es lo que más ayuda a la consistencia.
4. **Orden:** sigue la columna «#». Con 2–3 imágenes al día, la ola 1 se completa en unos 4 días:
   - 12 dic: 1 `patxi-a`, 2 `mascot-a` (y 3 `props-gift` si queda cupo)
   - 13 dic: 3 `props-gift`, 4 `team-a`
   - 14 dic: 5 `patxi-b`, 6 `bg-a`
   - 15 dic: 7 `marc-a`, 8 `yuki-a`, 9 `rafa-a`
5. **Formato:** pide horizontal (3:2, 1536×1024) y descarga a la máxima resolución. Guarda la imagen en `assets/sprites/` con el nombre exacto de la hoja (`.png` o `.jpg`).
6. Cada hoja que llegue se puede recortar ya: `python3 tools/cut_sheets.py patxi-a`. Revisa la hoja de contacto (`assets/sprites/cut/_contact/patxi-a.png`) antes de pedir la siguiente de esa familia.

### Con ElevenLabs `gemini-3-pro-image` (cuando haya cupo)
- **Mismo texto:** prompt maestro + hoja en un solo prompt, con los mismos adjuntos como imágenes de referencia (admite varias, así que se pueden añadir `lineup-actual.png` y la hoja modelo). Relación de aspecto **16:9**, resolución **2K** (4K solo para los fondos). Las cuadrículas valen igual: el recortador no depende del tamaño.
- El plan gratuito tiene un límite diario de imágenes y créditos limitados: **pide a Claude que genere solo cuando tú lo digas** y de una hoja en una. Una generación fallida también gasta cupo, así que no se reintenta sola.

### Si una hoja sale mal
En el mismo chat: `Same sheet, fix: …`. Los fallos típicos:
- `sprites are touching or cropped: leave wide white gaps around every sprite`
- `there are N sprites, I need exactly 12 in a 6 × 2 grid, same order`
- `remove all text, letters and numbers` · `remove the ground shadows`
- `the glasses/beard/towel/earrings are missing in poses 4 and 12`
- `the food must not be drawn: the plate must be empty`
- `draw the same scale as the attached sheet: the heads are too big`

Si el recortador avisa de celdas que faltan, la hoja de contacto las marca con una X roja: repite esa hoja o pide solo los sprites que faltan en una hoja aparte con la misma cuadrícula.

---

## PROMPT MAESTRO (pegar en inglés, delante de la hoja)

```
You are the art department for "Patxiscake", a small Basque burnt cheesecake brand in Seoul, founded by friends from the Basque Country and Spain and a Korean friend nicknamed "Patxi". We are building the 2D sprite assets of a cosy video-game-like universe. Our video team animates them in code for vertical Korean Instagram Reels, so every sheet must be clean and easy to cut.

The attached images are the source of truth for the characters and the drawing style. Copy faces, hair, glasses, clothes, colours and line quality exactly.

CAST (identical in every sheet):
- YUKI: the tallest (same height as Rafa). Side-swept dark-brown hair, gentle smile, brown towel over the shoulders, black long-sleeve top, charcoal-grey apron, dark-brown trousers.
- PATXI: Korean, same height as Marc, a bit shorter than Yuki and Rafa. Messy black fringe, round glasses with lavender lenses, big grin, black T-shirt, charcoal-grey apron, dark-brown trousers.
- MARC: same height as Patxi. Short wavy brown hair, short beard, round glasses with light-blue lenses, broad smile, black T-shirt, charcoal-grey apron, dark-brown trousers.
- RAFA: same height as Yuki. Dark voluminous curly hair, thick eyebrows, small silver hoop earrings, calm closed smile, black T-shirt, charcoal-grey apron, dark-brown trousers.
- MASCOT: a chunky piece of Basque burnt cheesecake, about 60% of Yuki's height. Golden-yellow body with toasted brown edges, golden-brown toasted caramel top (light-to-medium brown, NEVER black or burnt-looking), a warm-brown Basque txapela (beret with a tiny stalk) tilted on top, black dot eyes with a white highlight, pink blush, small open smile, tiny stubby arms and legs.

STYLE: hand-drawn felt-tip marker illustration, thick slightly wobbly dark-brown outlines, flat soft fills with a faint crayon texture, chibi proportions (big round head, short limbs), black dot eyes with a tiny white highlight, rosy cheeks. Warm Korean Instagram-toon mood. Palette: warm browns, cream, charcoal, toasted caramel, pastel accents (butter yellow, soft pink, mint, lilac, sky blue) and toasted orange #F08A24.

SHEET RULES:
1. Plain flat pure white background (#FFFFFF): no floor, no scenery, no gradients (except background sheets).
2. Exactly the grid I ask for, filled in reading order (left to right, top to bottom). Every sprite fully inside its own cell with wide white gaps around it. Nothing touches, overlaps or is cropped.
3. Same scale, line thickness and colours as the attachments. Characters keep their relative heights.
4. NO text, letters, numbers, logos or watermarks anywhere. Our code adds all Korean text.
5. NO ground shadows and no floating effect marks (hearts, sparkles, sweat drops, "!!") unless the cell asks for them: we add those as separate stickers.
6. NEVER draw cheesecake, slices or any food (the mascot is the only exception). Plates, spoons, tins and boxes are EMPTY: real cake photos are added later.
7. Side views face the viewer's right. Highest resolution, landscape.
```

---

## Hojas

<!-- BEGIN:SHEETS -->
<!-- Generado por tools/sheets_doc.py desde assets/sprites/sheets.json. No editar a mano. -->

| # | Ola | Hoja | Cuadrícula | Guardar como | Chat | Adjuntar (en orden) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | Patxi · poses básicas | 6×2 | `assets/sprites/patxi-a.png` | patxi | `patxi.png` + `lineup-actual.png` |
| 2 | 1 | Mascota · poses nuevas | 6×2 | `assets/sprites/mascot-a.png` | mascota | `mascot-v2.png` |
| 3 | 1 | Atrezo · regalo, envío, lanzamiento y Navidad | 6×4 | `assets/sprites/props-gift.png` | atrezo | `lineup-actual.png` |
| 4 | 1 | Equipo · momentos 1 | 3×2 | `assets/sprites/team-a.png` | equipo | `lineup-actual.png` + `mascot-v2.png` |
| 5 | 1 | Patxi · acciones con atrezo | 6×2 | `assets/sprites/patxi-b.png` | patxi | `patxi.png` + `patxi-a.png` |
| 6 | 1 | Fondos 1 · obrador, café y Seúl de noche | 3×1 | `assets/sprites/bg-a.png` | fondos | `lineup-actual.png` |
| 7 | 1 | Marc · poses básicas | 6×2 | `assets/sprites/marc-a.png` | marc | `marc.png` + `patxi-a.png` |
| 8 | 1 | Yuki · poses básicas | 6×2 | `assets/sprites/yuki-a.png` | yuki | `yuki.png` + `patxi-a.png` |
| 9 | 1 | Rafa · poses básicas | 6×2 | `assets/sprites/rafa-a.png` | rafa | `rafa.png` + `patxi-a.png` |
| 10 | 2 | Patxi · expresiones (busto) | 4×3 | `assets/sprites/patxi-face.png` | patxi | `patxi.png` + `patxi-a.png` |
| 11 | 2 | Mascota · atrezo y temas | 6×2 | `assets/sprites/mascot-b.png` | mascota | `mascot-v2.png` + `mascot-a.png` |
| 12 | 2 | Atrezo · obrador y horneado | 5×4 | `assets/sprites/props-bake.png` | atrezo | `lineup-actual.png` + `props-gift.png` |
| 13 | 2 | Fondos 2 · Seúl de día, casa y tienda | 3×1 | `assets/sprites/bg-b.png` | fondos | `lineup-actual.png` + `bg-a.png` |
| 14 | 2 | Fondos 3 · Donostia y País Vasco | 3×1 | `assets/sprites/bg-c.png` | fondos | `lineup-actual.png` + `bg-a.png` |
| 15 | 2 | Pegatinas · efectos y anotaciones | 6×4 | `assets/sprites/stickers-a.png` | atrezo | `lineup-actual.png` |
| 16 | 2 | Equipo · momentos 2 | 3×2 | `assets/sprites/team-b.png` | equipo | `lineup-actual.png` + `team-a.png` |
| 17 | 2 | Marc · acciones con atrezo | 6×2 | `assets/sprites/marc-b.png` | marc | `marc.png` + `patxi-b.png` |
| 18 | 2 | Yuki · acciones con atrezo | 6×2 | `assets/sprites/yuki-b.png` | yuki | `yuki.png` + `patxi-b.png` |
| 19 | 2 | Rafa · acciones con atrezo | 6×2 | `assets/sprites/rafa-b.png` | rafa | `rafa.png` + `patxi-b.png` |
| 20 | 3 | Marc · expresiones (busto) | 4×3 | `assets/sprites/marc-face.png` | marc | `marc.png` + `patxi-face.png` |
| 21 | 3 | Yuki · expresiones (busto) | 4×3 | `assets/sprites/yuki-face.png` | yuki | `yuki.png` + `patxi-face.png` |
| 22 | 3 | Rafa · expresiones (busto) | 4×3 | `assets/sprites/rafa-face.png` | rafa | `rafa.png` + `patxi-face.png` |
| 23 | 3 | Atrezo · viaje, Donostia, Seúl y B2B | 5×4 | `assets/sprites/props-world.png` | atrezo | `lineup-actual.png` + `props-gift.png` |
| 24 | 3 | Pegatinas · bocadillos, marcos y cielo | 6×4 | `assets/sprites/stickers-b.png` | atrezo | `lineup-actual.png` + `stickers-a.png` |
| 25 | 3 | Fondos 4 · Navidad, avión y lanzamiento | 3×1 | `assets/sprites/bg-d.png` | fondos | `lineup-actual.png` + `bg-a.png` |
| 26 | 3 | Secundarios (clientes, cafés, amona) | 4×2 | `assets/sprites/extras.png` | equipo | `lineup-actual.png` + `team-b.png` |

## Ola 1 · antes del lanzamiento (16 dic): lo mínimo para que los reels actúen

### 1 · Patxi · poses básicas → `assets/sprites/patxi-a.png`

- **Adjuntar:** `assets/characters/patxi.png`, `assets/characters/lineup-actual.png`. Si solo te deja uno, el primero. Si ya están en el chat «patxi», no hace falta repetirlos.
- **Sprites (12):** `patxi-idle`, `patxi-talk`, `patxi-wave`, `patxi-point`, `patxi-idea`, `patxi-present`, `patxi-surprised`, `patxi-think`, `patxi-cheer`, `patxi-thumbs-up`, `patxi-worried`, `patxi-walk`

```
SHEET patxi-a: PATXI full-body pose sheet. Keep his lavender round glasses visible in every pose, including the side view.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle: standing relaxed, arms down, gentle smile, exactly like the reference
2 talking to the viewer: mouth open, one hand raised palm up
3 waving hello with one hand high, big smile
4 pointing with the whole arm towards the viewer's right, body turned slightly, explaining face
5 index finger up, eyebrows raised, 'I've got an idea!' face
6 presenting: both open palms held out towards the viewer's right, as if showing a product, proud smile
7 surprised: both hands up by the face, mouth a big 'O', eyes wide
8 thinking: one hand on the chin, eyes looking up
9 cheering: jumping with both arms up, feet off the ground, eyes happily closed
10 thumbs up and a wink
11 worried: hands clasped, wavy mouth (no sweat drop, we add it)
12 walking, side view facing the viewer's right, mid-step
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 2 · Mascota · poses nuevas → `assets/sprites/mascot-a.png`

- **Adjuntar:** `assets/sprites/mascot-v2.png`. Si solo te deja uno, el primero. Si ya están en el chat «mascota», no hace falta repetirlos.
- **Sprites (11):** `mascot-talk`, `mascot-hat-lift`, `mascot-wink`, `mascot-point`, `mascot-think`, `mascot-shy`, `mascot-proud`, `mascot-sleepy`, `mascot-cry`, `mascot-run`, `mascot-sit`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET mascot-a: MASCOT pose sheet. Same mascot as the attached sheet: same shape, colours, caramelised top and tilted brown txapela in every pose.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the first pose of the reference (scale reference only)
2 talking, mouth open, one tiny arm raised
3 lifting its brown txapela with one hand to say hello
4 winking with the tongue out playfully
5 pointing with one tiny arm towards the viewer's right, explaining face
6 thinking, tiny hand on the chin, eyes looking up
7 shy, both tiny hands on the cheeks, big blush
8 proud, hands on hips, chest out, eyes closed, confident smile
9 sleepy, eyes closed, slightly tilted, peaceful
10 crying funny cartoon tears in two streams, mouth wobbly
11 running, side view facing the viewer's right, little legs blurred
12 sitting on the ground, legs stretched forward, relaxed smile
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 3 · Atrezo · regalo, envío, lanzamiento y Navidad → `assets/sprites/props-gift.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`. Si solo te deja uno, el primero. Si ya están en el chat «atrezo», no hace falta repetirlos.
- **Sprites (24):** `prop-box-closed`, `prop-box-open`, `prop-box-lid`, `prop-box-ribbon`, `prop-box-stack`, `prop-shopping-bag`, `prop-ribbon-bow`, `prop-gift-tag`, `prop-kraft-wrap`, `prop-ice-pack`, `prop-cooler-box`, `prop-truck`, `prop-phone`, `prop-calendar`, `prop-alarm-clock`, `prop-party-popper`, `prop-confetti`, `prop-megaphone`, `prop-magnifier`, `prop-xmas-tree`, `prop-wreath`, `prop-santa-hat`, `prop-presents`, `prop-crown`

```
SHEET props-gift: PROPS sheet: gift box, delivery, launch day and Christmas objects. Each object alone, drawn front or 3/4 view.
Layout: exactly 6 columns × 4 rows = 24 objects, evenly spaced, each centred in its cell, read left to right, top to bottom.
1 plain black gift box with lid, 3/4 view, no logo
2 the same black box open, lid off, empty inside lined with white parchment
3 the black lid alone, tilted
4 the black box tied with a cream satin ribbon bow
5 three black boxes stacked, slightly uneven
6 black paper shopping bag with rope handles, blank
7 cream satin ribbon bow alone
8 blank kraft paper gift tag with a string
9 folded sheet of kraft wrapping paper
10 blue gel ice pack with frost
11 white insulated delivery box, blank
12 small delivery truck, side view facing the viewer's right, blank sides
13 smartphone, front view, blank light-grey screen
14 blank tear-off calendar page with a red top band, no numbers
15 round twin-bell alarm clock, no numbers on the face
16 party popper cone, unexploded
17 burst of pastel confetti pieces and streamers as one compact cluster
18 small megaphone
19 magnifying glass
20 small decorated Christmas tree with a star on top
21 Christmas wreath with a red bow
22 Santa hat alone
23 pile of three wrapped presents in pastel paper with ribbons
24 small golden crown
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 4 · Equipo · momentos 1 → `assets/sprites/team-a.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/mascot-v2.png`. Si solo te deja uno, el primero. Si ya están en el chat «equipo», no hace falta repetirlos.
- **Sprites (6):** `group-all-wave`, `group-highfive`, `group-box-carry`, `group-plate-around`, `group-suitcase`, `group-mascot-on-head`

```
SHEET team-a: TEAM MOMENTS sheet. Each cell is one separate group scene with the cast at the same scale as the pose sheets. Keep heights: Yuki = Rafa tallest, Patxi = Marc a bit shorter, mascot about 60% of Yuki.
Layout: exactly 3 columns × 2 rows = 6 separate group scenes, evenly spaced, read left to right, top to bottom. Wide white gaps between scenes; figures of one scene may touch each other but never the next scene.
1 Yuki, Patxi, Marc and Rafa standing in a row in that order, with the mascot at the right end, all waving
2 Patxi and Marc high-fiving, jumping a little
3 Yuki and Rafa carrying one big plain black box together, side by side
4 the four friends huddled around an EMPTY white plate that Patxi holds, all excited
5 Patxi pulling a suitcase and waving goodbye, the mascot sitting on top of the suitcase
6 the mascot sitting on Patxi's head, both smiling at the viewer
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 5 · Patxi · acciones con atrezo → `assets/sprites/patxi-b.png`

- **Adjuntar:** `assets/characters/patxi.png`, `assets/sprites/patxi-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «patxi», no hace falta repetirlos.
- **Sprites (11):** `patxi-plate`, `patxi-plate-offer`, `patxi-box-hold`, `patxi-box-give`, `patxi-yum`, `patxi-spoon`, `patxi-phone`, `patxi-sign`, `patxi-mitts`, `patxi-run`, `patxi-bow`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET patxi-b: PATXI action sheet, same scale as his pose sheet. Keep his lavender round glasses in every pose.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the reference (scale reference only)
2 holding an EMPTY white plate at chest height with both hands, smiling
3 3/4 view facing the viewer's right, offering an EMPTY white plate forward with both hands
4 holding a plain black gift box (no logo) in front of the chest with both hands, happy
5 3/4 view facing the viewer's right, holding the same black gift box out with both hands, giving it as a present, slight bow
6 eyes closed in bliss, both hands on the cheeks, little smile, as if tasting something delicious (no food drawn)
7 holding an EMPTY wooden spoon near the mouth, eyes closed, tasting face
8 looking down at a smartphone with a blank light-grey screen, held with both hands, excited
9 holding a blank white sign (an empty rectangle with a dark outline) above the head with both arms
10 wearing thick oven mitts, holding an EMPTY round cake tin lined with crumpled parchment paper
11 running fast, side view facing the viewer's right, arms pumping
12 polite Korean bow: upper body bent forward about 45 degrees, hands at the sides, eyes closed
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 6 · Fondos 1 · obrador, café y Seúl de noche → `assets/sprites/bg-a.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`. Si solo te deja uno, el primero. Si ya están en el chat «fondos», no hace falta repetirlos.
- **Sprites (3):** `bg-kitchen`, `bg-cafe`, `bg-seoul-night`

```
SHEET bg-a: BACKGROUND sheet: 3 separate tall portrait 9:16 panels side by side, separated by wide white gutters. Empty scenes, no people. Simple, flat, uncluttered; keep the top third calm (plain wall or sky) for big captions and leave an empty floor area in the lower half where characters will stand.
Layout: exactly 3 tall portrait 9:16 panels side by side, each filled edge to edge with its scene, with wide pure-white gutters between and around the panels.
1 cosy small bakery kitchen: deck oven on the left, steel work table, shelves with bowls, warm cream walls
2 small specialty café counter with an espresso machine and an EMPTY glass display fridge, wooden counter
3 Seoul side street at night: soft navy sky with a few stars and a moon, low-rise shops with warm windows and blank signs
Reminder: no people, no text, no letters or numbers on signs, no logos. Same marker style as the cast.
```

### 7 · Marc · poses básicas → `assets/sprites/marc-a.png`

- **Adjuntar:** `assets/characters/marc.png`, `assets/sprites/patxi-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «marc», no hace falta repetirlos.
- **Sprites (12):** `marc-idle`, `marc-talk`, `marc-wave`, `marc-point`, `marc-idea`, `marc-present`, `marc-surprised`, `marc-think`, `marc-cheer`, `marc-thumbs-up`, `marc-worried`, `marc-walk`

```
SHEET marc-a: MARC full-body pose sheet, same poses and grid as the attached Patxi sheet. Keep his short beard and light-blue round glasses in every pose.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle: standing relaxed, arms down, gentle smile, exactly like the reference
2 talking to the viewer: mouth open, one hand raised palm up
3 waving hello with one hand high, big smile
4 pointing with the whole arm towards the viewer's right, body turned slightly, explaining face
5 index finger up, eyebrows raised, 'I've got an idea!' face
6 presenting: both open palms held out towards the viewer's right, as if showing a product, proud smile
7 surprised: both hands up by the face, mouth a big 'O', eyes wide
8 thinking: one hand on the chin, eyes looking up
9 cheering: jumping with both arms up, feet off the ground, eyes happily closed
10 thumbs up and a wink
11 worried: hands clasped, wavy mouth (no sweat drop, we add it)
12 walking, side view facing the viewer's right, mid-step
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 8 · Yuki · poses básicas → `assets/sprites/yuki-a.png`

- **Adjuntar:** `assets/characters/yuki.png`, `assets/sprites/patxi-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «yuki», no hace falta repetirlos.
- **Sprites (12):** `yuki-idle`, `yuki-talk`, `yuki-wave`, `yuki-point`, `yuki-idea`, `yuki-present`, `yuki-surprised`, `yuki-think`, `yuki-cheer`, `yuki-thumbs-up`, `yuki-worried`, `yuki-walk`

```
SHEET yuki-a: YUKI full-body pose sheet, same poses and grid as the attached Patxi sheet. Keep his brown towel over the shoulders and black long-sleeve top in every pose.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle: standing relaxed, arms down, gentle smile, exactly like the reference
2 talking to the viewer: mouth open, one hand raised palm up
3 waving hello with one hand high, big smile
4 pointing with the whole arm towards the viewer's right, body turned slightly, explaining face
5 index finger up, eyebrows raised, 'I've got an idea!' face
6 presenting: both open palms held out towards the viewer's right, as if showing a product, proud smile
7 surprised: both hands up by the face, mouth a big 'O', eyes wide
8 thinking: one hand on the chin, eyes looking up
9 cheering: jumping with both arms up, feet off the ground, eyes happily closed
10 thumbs up and a wink
11 worried: hands clasped, wavy mouth (no sweat drop, we add it)
12 walking, side view facing the viewer's right, mid-step
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 9 · Rafa · poses básicas → `assets/sprites/rafa-a.png`

- **Adjuntar:** `assets/characters/rafa.png`, `assets/sprites/patxi-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «rafa», no hace falta repetirlos.
- **Sprites (12):** `rafa-idle`, `rafa-talk`, `rafa-wave`, `rafa-point`, `rafa-idea`, `rafa-present`, `rafa-surprised`, `rafa-think`, `rafa-cheer`, `rafa-thumbs-up`, `rafa-worried`, `rafa-walk`

```
SHEET rafa-a: RAFA full-body pose sheet, same poses and grid as the attached Patxi sheet. Keep his curly hair, thick eyebrows and silver hoop earrings in every pose.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle: standing relaxed, arms down, gentle smile, exactly like the reference
2 talking to the viewer: mouth open, one hand raised palm up
3 waving hello with one hand high, big smile
4 pointing with the whole arm towards the viewer's right, body turned slightly, explaining face
5 index finger up, eyebrows raised, 'I've got an idea!' face
6 presenting: both open palms held out towards the viewer's right, as if showing a product, proud smile
7 surprised: both hands up by the face, mouth a big 'O', eyes wide
8 thinking: one hand on the chin, eyes looking up
9 cheering: jumping with both arms up, feet off the ground, eyes happily closed
10 thumbs up and a wink
11 worried: hands clasped, wavy mouth (no sweat drop, we add it)
12 walking, side view facing the viewer's right, mid-step
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

## Ola 2 · campaña de Navidad y temas de origen y proceso

### 10 · Patxi · expresiones (busto) → `assets/sprites/patxi-face.png`

- **Adjuntar:** `assets/characters/patxi.png`, `assets/sprites/patxi-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «patxi», no hace falta repetirlos.
- **Sprites (12):** `patxi-face-smile`, `patxi-face-laugh`, `patxi-face-talk`, `patxi-face-wink`, `patxi-face-surprised`, `patxi-face-shocked`, `patxi-face-heart-eyes`, `patxi-face-star-eyes`, `patxi-face-happy-tears`, `patxi-face-sad`, `patxi-face-pout`, `patxi-face-sleepy`

```
SHEET patxi-face: PATXI expression sheet: head-and-shoulders busts, front-facing, all the same size, cut off flat just below the shoulders. Glasses always visible; the eyes are drawn through the lavender lenses.
Layout: exactly 4 columns × 3 rows = 12 busts, evenly spaced, read left to right, top to bottom. Every head the same size.
1 gentle smile
2 laughing, eyes closed, mouth wide open
3 talking, mouth half open, eyebrows up
4 wink with a small grin
5 surprised, eyes wide, mouth 'O'
6 shocked: face turning pale blue at the top, mouth hanging open, dot pupils
7 heart-shaped eyes, blushing, dreamy smile
8 sparkling star-shaped eyes, excited open smile
9 touched, happy tears streaming, wobbly smile
10 sad, droopy eyebrows, small frown
11 pouting, cheeks puffed, grumpy-cute
12 sleepy, eyes half closed, small yawn
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 11 · Mascota · atrezo y temas → `assets/sprites/mascot-b.png`

- **Adjuntar:** `assets/sprites/mascot-v2.png`, `assets/sprites/mascot-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «mascota», no hace falta repetirlos.
- **Sprites (11):** `mascot-sign`, `mascot-box-peek`, `mascot-box-carry`, `mascot-plate-sit`, `mascot-suitcase`, `mascot-calendar`, `mascot-popper`, `mascot-megaphone`, `mascot-magnifier`, `mascot-xmas`, `mascot-ice`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET mascot-b: MASCOT theme sheet, same mascot and scale as before. Objects are plain, with no text or logos.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the first pose of the reference (scale reference only)
2 holding a blank white sign (empty rectangle) above its head with both arms
3 peeking out of an open plain black gift box, only the top half visible
4 carrying a plain black gift box bigger than itself, wobbling, determined face
5 sitting on an EMPTY white plate, happy
6 side view facing the viewer's right, pulling a small brown suitcase, excited
7 hugging a blank calendar page (red top band, no numbers), excited
8 pulling a party popper, a burst of confetti doodles coming out
9 shouting happily into a small megaphone
10 holding a big magnifying glass like a detective, one eye big through the lens
11 wearing a red knitted scarf, a sprig of holly on its txapela, cheering
12 hugging a blue ice pack, chilly but happy face
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 12 · Atrezo · obrador y horneado → `assets/sprites/props-bake.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/props-gift.png`. Si solo te deja uno, el primero. Si ya están en el chat «atrezo», no hace falta repetirlos.
- **Sprites (20):** `prop-oven-closed`, `prop-oven-open`, `prop-mixing-bowl`, `prop-whisk`, `prop-cream-cheese`, `prop-eggs`, `prop-sugar-bag`, `prop-cream-carton`, `prop-cake-tin`, `prop-parchment`, `prop-timer`, `prop-oven-mitts`, `prop-cooling-rack`, `prop-spatula`, `prop-wooden-spoon`, `prop-cake-knife`, `prop-plate`, `prop-fork`, `prop-coffee-cup`, `prop-apron`

```
SHEET props-bake: PROPS sheet: bakery and baking-process objects, same style and scale as the attached props sheet. Containers are seen from the side so their contents are not visible.
Layout: exactly 5 columns × 4 rows = 20 objects, evenly spaced, each centred in its cell, read left to right, top to bottom.
1 deck oven, closed, steel front with a small window
2 the same deck oven open, warm orange glow inside, empty
3 steel mixing bowl from the side with a whisk sticking out, contents not visible
4 balloon whisk
5 foil-wrapped block of cream cheese, blank
6 three eggs
7 paper sugar bag, blank
8 carton of cream, blank
9 EMPTY round springform tin lined with crumpled parchment paper
10 crumpled sheet of white parchment paper
11 round kitchen timer, no numbers
12 pair of thick oven mitts
13 empty wire cooling rack
14 silicone spatula
15 wooden spoon
16 cake knife
17 EMPTY white plate, 3/4 view
18 dessert fork
19 coffee cup on a saucer with three wavy steam lines
20 charcoal-grey apron hanging alone, like the team's
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 13 · Fondos 2 · Seúl de día, casa y tienda → `assets/sprites/bg-b.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/bg-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «fondos», no hace falta repetirlos.
- **Sprites (3):** `bg-seoul-day`, `bg-apartment`, `bg-shopfront`

```
SHEET bg-b: BACKGROUND sheet, same format and style as the attached background sheet: 3 portrait 9:16 panels, white gutters, no people, calm top third, empty floor in the lower half.
Layout: exactly 3 tall portrait 9:16 panels side by side, each filled edge to edge with its scene, with wide pure-white gutters between and around the panels.
1 Seoul side street by day: pale blue sky, low-rise shops, a few trees, blank signs
2 cosy Korean apartment living room with a low table and a floor cushion, window with daylight
3 front of a small bakery shop with a striped awning, big window and a BLANK sign board
Reminder: no people, no text, no letters or numbers on signs, no logos. Same marker style as the cast.
```

### 14 · Fondos 3 · Donostia y País Vasco → `assets/sprites/bg-c.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/bg-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «fondos», no hace falta repetirlos.
- **Sprites (3):** `bg-donostia`, `bg-la-concha`, `bg-basque-hills`

```
SHEET bg-c: BACKGROUND sheet, same format and style as the attached background sheet. Basque Country / San Sebastián scenes with light blue and green tones.
Layout: exactly 3 tall portrait 9:16 panels side by side, each filled edge to edge with its scene, with wide pure-white gutters between and around the panels.
1 San Sebastián old-town street: narrow stone street, tall buildings with wooden balconies and flower pots, blank shop signs
2 La Concha bay: calm sea, golden sand, white railing, green island and hills in the distance
3 green Basque hills with a white stone farmhouse (caserío) with red roof, a few sheep, soft clouds
Reminder: no people, no text, no letters or numbers on signs, no logos. Same marker style as the cast.
```

### 15 · Pegatinas · efectos y anotaciones → `assets/sprites/stickers-a.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`. Si solo te deja uno, el primero. Si ya están en el chat «atrezo», no hace falta repetirlos.
- **Sprites (24):** `sticker-heart`, `sticker-hearts`, `sticker-sparkle`, `sticker-sparkles`, `sticker-starburst`, `sticker-exclaim`, `sticker-question`, `sticker-sweat`, `sticker-tear`, `sticker-anger`, `sticker-steam`, `sticker-flame`, `sticker-smoke`, `sticker-dust`, `sticker-speed-lines`, `sticker-sleep-lines`, `sticker-music`, `sticker-bulb`, `sticker-check`, `sticker-x`, `sticker-circle`, `sticker-arrow-curved`, `sticker-arrow-squiggly`, `sticker-highlight`

```
SHEET stickers-a: STICKER & EFFECT DOODLES sheet: cartoon effect marks in the same wobbly marker line, each one a compact separate cluster. Punctuation marks are drawn as doodle shapes; no letters or digits.
Layout: exactly 6 columns × 4 rows = 24 stickers, evenly spaced, each centred in its cell, read left to right, top to bottom.
1 red heart
2 three small pink hearts in a cluster
3 one four-point yellow sparkle
4 cluster of three sparkles
5 empty spiky starburst 'pop' shape, yellow with dark outline
6 two exclamation marks as doodle strokes
7 question mark as a doodle stroke
8 light blue sweat drop
9 single tear drop
10 cartoon anger vein mark (red cross shape)
11 three wavy steam lines
12 small cartoon flame (for a 'burnt' joke)
13 small grey puff of smoke
14 motion dust cloud puffs for running
15 four horizontal speed lines
16 three wavy sleep lines rising, no letters
17 two music notes
18 glowing light bulb
19 green check mark
20 red X made of two marker strokes
21 red hand-drawn circle loop, open in the middle
22 red curved arrow
23 orange squiggly arrow
24 yellow highlighter swipe
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 16 · Equipo · momentos 2 → `assets/sprites/team-b.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/team-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «equipo», no hace falta repetirlos.
- **Sprites (6):** `group-bow-thanks`, `group-christmas`, `group-launch-cheer`, `group-selfie`, `group-handshake`, `group-bake-line`

```
SHEET team-b: TEAM MOMENTS sheet 2, same scale and style as the attached team sheet.
Layout: exactly 3 columns × 2 rows = 6 separate group scenes, evenly spaced, read left to right, top to bottom. Wide white gaps between scenes; figures of one scene may touch each other but never the next scene.
1 Yuki, Patxi, Marc and Rafa bowing together in a row, the mascot bowing at the end
2 the four friends in red and green knitted scarves cheering, the mascot with holly on its txapela
3 the four friends cheering with party poppers, confetti doodles flying, the mascot jumping
4 Patxi holding a phone up for a group selfie, the others making V signs, the mascot in front
5 Marc shaking hands with a friendly Korean café owner (woman, short bob hair, mustard apron), both smiling
6 Yuki opening a deck oven, Rafa holding an EMPTY baking tray, Patxi and Marc watching curiously
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 17 · Marc · acciones con atrezo → `assets/sprites/marc-b.png`

- **Adjuntar:** `assets/characters/marc.png`, `assets/sprites/patxi-b.png`. Si solo te deja uno, el primero. Si ya están en el chat «marc», no hace falta repetirlos.
- **Sprites (11):** `marc-plate`, `marc-plate-offer`, `marc-box-hold`, `marc-box-give`, `marc-yum`, `marc-spoon`, `marc-phone`, `marc-sign`, `marc-mitts`, `marc-run`, `marc-bow`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET marc-b: MARC action sheet, same poses and grid as the attached Patxi action sheet. Keep his beard and light-blue round glasses.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the reference (scale reference only)
2 holding an EMPTY white plate at chest height with both hands, smiling
3 3/4 view facing the viewer's right, offering an EMPTY white plate forward with both hands
4 holding a plain black gift box (no logo) in front of the chest with both hands, happy
5 3/4 view facing the viewer's right, holding the same black gift box out with both hands, giving it as a present, slight bow
6 eyes closed in bliss, both hands on the cheeks, little smile, as if tasting something delicious (no food drawn)
7 holding an EMPTY wooden spoon near the mouth, eyes closed, tasting face
8 looking down at a smartphone with a blank light-grey screen, held with both hands, excited
9 holding a blank white sign (an empty rectangle with a dark outline) above the head with both arms
10 wearing thick oven mitts, holding an EMPTY round cake tin lined with crumpled parchment paper
11 running fast, side view facing the viewer's right, arms pumping
12 polite Korean bow: upper body bent forward about 45 degrees, hands at the sides, eyes closed
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 18 · Yuki · acciones con atrezo → `assets/sprites/yuki-b.png`

- **Adjuntar:** `assets/characters/yuki.png`, `assets/sprites/patxi-b.png`. Si solo te deja uno, el primero. Si ya están en el chat «yuki», no hace falta repetirlos.
- **Sprites (11):** `yuki-plate`, `yuki-plate-offer`, `yuki-box-hold`, `yuki-box-give`, `yuki-yum`, `yuki-spoon`, `yuki-phone`, `yuki-sign`, `yuki-mitts`, `yuki-run`, `yuki-bow`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET yuki-b: YUKI action sheet, same poses and grid as the attached Patxi action sheet. Keep his towel over the shoulders.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the reference (scale reference only)
2 holding an EMPTY white plate at chest height with both hands, smiling
3 3/4 view facing the viewer's right, offering an EMPTY white plate forward with both hands
4 holding a plain black gift box (no logo) in front of the chest with both hands, happy
5 3/4 view facing the viewer's right, holding the same black gift box out with both hands, giving it as a present, slight bow
6 eyes closed in bliss, both hands on the cheeks, little smile, as if tasting something delicious (no food drawn)
7 holding an EMPTY wooden spoon near the mouth, eyes closed, tasting face
8 looking down at a smartphone with a blank light-grey screen, held with both hands, excited
9 holding a blank white sign (an empty rectangle with a dark outline) above the head with both arms
10 wearing thick oven mitts, holding an EMPTY round cake tin lined with crumpled parchment paper
11 running fast, side view facing the viewer's right, arms pumping
12 polite Korean bow: upper body bent forward about 45 degrees, hands at the sides, eyes closed
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 19 · Rafa · acciones con atrezo → `assets/sprites/rafa-b.png`

- **Adjuntar:** `assets/characters/rafa.png`, `assets/sprites/patxi-b.png`. Si solo te deja uno, el primero. Si ya están en el chat «rafa», no hace falta repetirlos.
- **Sprites (11):** `rafa-plate`, `rafa-plate-offer`, `rafa-box-hold`, `rafa-box-give`, `rafa-yum`, `rafa-spoon`, `rafa-phone`, `rafa-sign`, `rafa-mitts`, `rafa-run`, `rafa-bow`
- La celda 1 es la referencia de escala (anchor): no se guarda, sirve para calcular la altura relativa.

```
SHEET rafa-b: RAFA action sheet, same poses and grid as the attached Patxi action sheet. Keep his curly hair and hoop earrings.
Layout: exactly 6 columns × 2 rows = 12 full-body sprites, evenly spaced, read left to right, top to bottom. Same scale in every cell; in each row the feet stand on one invisible line.
1 idle, identical to the reference (scale reference only)
2 holding an EMPTY white plate at chest height with both hands, smiling
3 3/4 view facing the viewer's right, offering an EMPTY white plate forward with both hands
4 holding a plain black gift box (no logo) in front of the chest with both hands, happy
5 3/4 view facing the viewer's right, holding the same black gift box out with both hands, giving it as a present, slight bow
6 eyes closed in bliss, both hands on the cheeks, little smile, as if tasting something delicious (no food drawn)
7 holding an EMPTY wooden spoon near the mouth, eyes closed, tasting face
8 looking down at a smartphone with a blank light-grey screen, held with both hands, excited
9 holding a blank white sign (an empty rectangle with a dark outline) above the head with both arms
10 wearing thick oven mitts, holding an EMPTY round cake tin lined with crumpled parchment paper
11 running fast, side view facing the viewer's right, arms pumping
12 polite Korean bow: upper body bent forward about 45 degrees, hands at the sides, eyes closed
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

## Ola 3 · cuando haya cupo

### 20 · Marc · expresiones (busto) → `assets/sprites/marc-face.png`

- **Adjuntar:** `assets/characters/marc.png`, `assets/sprites/patxi-face.png`. Si solo te deja uno, el primero. Si ya están en el chat «marc», no hace falta repetirlos.
- **Sprites (12):** `marc-face-smile`, `marc-face-laugh`, `marc-face-talk`, `marc-face-wink`, `marc-face-surprised`, `marc-face-shocked`, `marc-face-heart-eyes`, `marc-face-star-eyes`, `marc-face-happy-tears`, `marc-face-sad`, `marc-face-pout`, `marc-face-sleepy`

```
SHEET marc-face: MARC expression sheet, same expressions, framing and grid as the attached Patxi expression sheet. Beard and light-blue glasses always visible.
Layout: exactly 4 columns × 3 rows = 12 busts, evenly spaced, read left to right, top to bottom. Every head the same size.
1 gentle smile
2 laughing, eyes closed, mouth wide open
3 talking, mouth half open, eyebrows up
4 wink with a small grin
5 surprised, eyes wide, mouth 'O'
6 shocked: face turning pale blue at the top, mouth hanging open, dot pupils
7 heart-shaped eyes, blushing, dreamy smile
8 sparkling star-shaped eyes, excited open smile
9 touched, happy tears streaming, wobbly smile
10 sad, droopy eyebrows, small frown
11 pouting, cheeks puffed, grumpy-cute
12 sleepy, eyes half closed, small yawn
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 21 · Yuki · expresiones (busto) → `assets/sprites/yuki-face.png`

- **Adjuntar:** `assets/characters/yuki.png`, `assets/sprites/patxi-face.png`. Si solo te deja uno, el primero. Si ya están en el chat «yuki», no hace falta repetirlos.
- **Sprites (12):** `yuki-face-smile`, `yuki-face-laugh`, `yuki-face-talk`, `yuki-face-wink`, `yuki-face-surprised`, `yuki-face-shocked`, `yuki-face-heart-eyes`, `yuki-face-star-eyes`, `yuki-face-happy-tears`, `yuki-face-sad`, `yuki-face-pout`, `yuki-face-sleepy`

```
SHEET yuki-face: YUKI expression sheet, same expressions, framing and grid as the attached Patxi expression sheet. Towel visible on the shoulders.
Layout: exactly 4 columns × 3 rows = 12 busts, evenly spaced, read left to right, top to bottom. Every head the same size.
1 gentle smile
2 laughing, eyes closed, mouth wide open
3 talking, mouth half open, eyebrows up
4 wink with a small grin
5 surprised, eyes wide, mouth 'O'
6 shocked: face turning pale blue at the top, mouth hanging open, dot pupils
7 heart-shaped eyes, blushing, dreamy smile
8 sparkling star-shaped eyes, excited open smile
9 touched, happy tears streaming, wobbly smile
10 sad, droopy eyebrows, small frown
11 pouting, cheeks puffed, grumpy-cute
12 sleepy, eyes half closed, small yawn
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 22 · Rafa · expresiones (busto) → `assets/sprites/rafa-face.png`

- **Adjuntar:** `assets/characters/rafa.png`, `assets/sprites/patxi-face.png`. Si solo te deja uno, el primero. Si ya están en el chat «rafa», no hace falta repetirlos.
- **Sprites (12):** `rafa-face-smile`, `rafa-face-laugh`, `rafa-face-talk`, `rafa-face-wink`, `rafa-face-surprised`, `rafa-face-shocked`, `rafa-face-heart-eyes`, `rafa-face-star-eyes`, `rafa-face-happy-tears`, `rafa-face-sad`, `rafa-face-pout`, `rafa-face-sleepy`

```
SHEET rafa-face: RAFA expression sheet, same expressions, framing and grid as the attached Patxi expression sheet. Curly hair and earrings visible.
Layout: exactly 4 columns × 3 rows = 12 busts, evenly spaced, read left to right, top to bottom. Every head the same size.
1 gentle smile
2 laughing, eyes closed, mouth wide open
3 talking, mouth half open, eyebrows up
4 wink with a small grin
5 surprised, eyes wide, mouth 'O'
6 shocked: face turning pale blue at the top, mouth hanging open, dot pupils
7 heart-shaped eyes, blushing, dreamy smile
8 sparkling star-shaped eyes, excited open smile
9 touched, happy tears streaming, wobbly smile
10 sad, droopy eyebrows, small frown
11 pouting, cheeks puffed, grumpy-cute
12 sleepy, eyes half closed, small yawn
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 23 · Atrezo · viaje, Donostia, Seúl y B2B → `assets/sprites/props-world.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/props-gift.png`. Si solo te deja uno, el primero. Si ya están en el chat «atrezo», no hace falta repetirlos.
- **Sprites (20):** `prop-txapela`, `prop-airplane`, `prop-suitcase`, `prop-passport`, `prop-ticket`, `prop-map-pin`, `prop-map`, `prop-globe`, `prop-lighthouse`, `prop-sailboat`, `prop-seagull`, `prop-sea-wave`, `prop-basque-hill`, `prop-seoul-tower`, `prop-hanok`, `prop-takeaway-cup`, `prop-chalkboard`, `prop-awning`, `prop-display-fridge`, `prop-laptop`

```
SHEET props-world: PROPS sheet: travel, Basque Country, Seoul and café-business objects, same style and scale as the attached props sheet.
Layout: exactly 5 columns × 4 rows = 20 objects, evenly spaced, each centred in its cell, read left to right, top to bottom.
1 warm-brown Basque txapela (beret) alone, tiny stalk on top
2 small cute airplane, side view facing the viewer's right
3 brown suitcase with a handle
4 passport, blank cover
5 plane ticket, blank
6 red map pin
7 folded paper map, no labels
8 small desk globe
9 small white lighthouse on a rock
10 small sailboat
11 seagull in flight
12 single curling sea wave
13 small green hill with a white farmhouse (caserío)
14 N Seoul Tower on a small green hill
15 small hanok house with a curved tiled roof
16 takeaway coffee cup with lid, blank
17 A-frame café chalkboard sign, blank dark board
18 striped shop awning piece
19 EMPTY glass cake display fridge
20 open laptop, blank light-grey screen
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 24 · Pegatinas · bocadillos, marcos y cielo → `assets/sprites/stickers-b.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/stickers-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «atrezo», no hace falta repetirlos.
- **Sprites (24):** `sticker-bubble-round`, `sticker-bubble-shout`, `sticker-bubble-thought`, `sticker-bubble-rect`, `sticker-banner`, `sticker-label-yellow`, `sticker-label-pink`, `sticker-label-mint`, `sticker-label-lilac`, `sticker-washi-yellow`, `sticker-washi-pink`, `sticker-washi-mint`, `sticker-note`, `sticker-polaroid`, `sticker-frame-scallop`, `sticker-stamp`, `sticker-sun`, `sticker-moon`, `sticker-cloud`, `sticker-star`, `sticker-snowflake`, `sticker-bookmark`, `sticker-hand-point`, `sticker-badge-circle`

```
SHEET stickers-b: STICKER sheet 2: empty bubbles, frames, tapes and sky icons in the same marker style as the attached sticker sheet. Everything EMPTY: no text inside.
Layout: exactly 6 columns × 4 rows = 24 stickers, evenly spaced, each centred in its cell, read left to right, top to bottom.
1 round speech bubble, empty
2 spiky shout bubble, empty
3 cloud thought bubble with little circles, empty
4 rounded rectangle speech bubble, empty
5 ribbon banner with folded ends, empty
6 butter-yellow rectangular label sticker, slightly tilted, empty
7 soft pink label sticker, tilted the other way, empty
8 mint label sticker, empty
9 lilac label sticker, empty
10 strip of yellow washi tape
11 strip of pink washi tape
12 strip of mint washi tape
13 torn paper note, empty
14 instant-photo frame, white border, photo area plain light grey and empty
15 scalloped round frame, plain light-grey centre, empty
16 round postage-stamp style badge, empty
17 smiling sun
18 crescent moon
19 fluffy cloud
20 yellow star
21 snowflake
22 yellow bookmark ribbon
23 cartoon pointing hand icon, pointing to the viewer's right
24 blank round badge, butter yellow with dark outline
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

### 25 · Fondos 4 · Navidad, avión y lanzamiento → `assets/sprites/bg-d.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/bg-a.png`. Si solo te deja uno, el primero. Si ya están en el chat «fondos», no hace falta repetirlos.
- **Sprites (3):** `bg-xmas-room`, `bg-plane-window`, `bg-launch-stage`

```
SHEET bg-d: BACKGROUND sheet, same format and style as the attached background sheet.
Layout: exactly 3 tall portrait 9:16 panels side by side, each filled edge to edge with its scene, with wide pure-white gutters between and around the panels.
1 cosy room at Christmas: decorated tree, fairy lights, window with falling snow
2 view through an airplane window: clouds and blue sky, the window frame filling the panel
3 small stage with red curtains, two spotlights and a BLANK banner, confetti doodles
Reminder: no people, no text, no letters or numbers on signs, no logos. Same marker style as the cast.
```

### 26 · Secundarios (clientes, cafés, amona) → `assets/sprites/extras.png`

- **Adjuntar:** `assets/characters/lineup-actual.png`, `assets/sprites/team-b.png`. Si solo te deja uno, el primero. Si ya están en el chat «equipo», no hace falta repetirlos.
- **Sprites (8):** `extra-cafe-owner`, `extra-barista`, `extra-customer-a`, `extra-customer-b`, `extra-office`, `extra-kid`, `extra-amona`, `extra-courier`

```
SHEET extras: SUPPORTING CHARACTERS sheet: generic people (not the team), same chibi style and scale, each standing idle and smiling, front view. They must NOT wear the team's black T-shirt and grey apron.
Layout: exactly 4 columns × 2 rows = 8 full-body characters, evenly spaced, read left to right, top to bottom. Same scale as the team; feet on one invisible line per row.
1 Korean café owner: woman, short bob hair, mustard apron (same as in team sheet 2)
2 young barista with a cap and a green apron
3 young woman with long hair, beige coat and a tote bag
4 young man in a hoodie with round glasses
5 office worker in a shirt with a lanyard
6 small child in a puffy winter jacket
7 Basque grandmother: grey hair bun, dark cardigan, warm smile
8 delivery courier with a cap holding a parcel
Reminder: plain pure white background, wide white gaps, nothing touching or cropped; no text, letters, numbers, logos, ground shadows or extra floating marks.
```

Total: 26 hojas nuevas, 306 sprites (más los 6 de la mascota v2).
<!-- END:SHEETS -->

---

## Después: recortar y usar
```bash
python3 tools/cut_sheets.py --list        # qué hojas faltan, cuáles están listas
python3 tools/cut_sheets.py               # recorta todas las presentes
```
Salen PNG transparentes en `assets/sprites/cut/` (`patxi-point.png`, `prop-box-closed.png`, `bg-kitchen.png`…), `assets/sprites/sprites.json` con tamaños y altura relativa, y las hojas de contacto en `assets/sprites/cut/_contact/`. Cómo se usan en las escenas: ver `README.md`.
