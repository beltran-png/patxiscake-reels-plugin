# Inventario de sprites de Patxiscake (11 dic 2026)

Qué recursos necesita cada reel, cuáles dibuja ya el código y cuáles hay que pedir a la IA de imagen. Las hojas y los nombres exactos están en `PROMPT-sprite-sheets.md` (generado desde `assets/sprites/sheets.json`).

## Lo que falta hoy (auditoría del reel 01 y de las referencias)
- **Los personajes no actúan.** Solo hay una pose de pie por persona; el reel 01 los anima con pop, balanceo y squash. En las referencias la protagonista señala, se sorprende, camina, sostiene cosas y aparece en primer plano reaccionando, y cambia de pose cada 1,5–3 s.
- **La mitad inferior queda vacía** y casi todo pasa sobre el escenario crema. Las referencias cambian de lugar (calle de noche, playa, museo, montaña) con fondos sencillos dibujados.
- **Sin atrezo propio:** la caja negra, el horno, el calendario o el avión no existen todavía; el plato se dibuja en código.
- **La mascota v2 tiene 6 poses**, todas de frente y sin objetos: no puede hablar, señalar, correr ni llevar la caja.
- **Sin secundarios:** clientes, dueños de cafés o la amona para el origen. Las referencias usan un personaje secundario (gato) en casi todos los planos; ese papel lo hace la mascota.

## Ya lo hace el código (no se pide a la IA)
Subtítulos grandes, etiquetas tipo pegatina con texto coreano, iconos de número (Gaegu, borde tembloroso), círculos, aspas, flechas y subrayados de rotulador, plato sencillo, escenario crema con suelo de papel rasgado, cielo de noche con estrellas, cifras y fechas, y la tarta (siempre foto real recortada de `assets/refs/cut/`). La hoja `stickers-a` repite algunas de estas marcas en versión dibujada a mano, para variar, pero no son imprescindibles.

## Necesidades por momento de la fórmula
| Momento | Qué tiene que pasar en pantalla | Sprites |
| --- | --- | --- |
| Gancho (0–3 s) | Reacción fuerte o contradicción: cara de sorpresa en primer plano, mascota asustada, «¿quemada?» | `*-surprised`, `*-face-shocked`, `mascot-cry`, `sticker-flame`, `sticker-smoke`, `sticker-question` |
| Promesa de lista | El narrador habla al espectador y enseña algo | `patxi-talk`, `patxi-present`, `patxi-idea`, `mascot-talk`, `mascot-point` |
| Lista de 3 | Cada punto con su objeto, alguien que señala y una reacción | `*-point`, `*-plate`, `*-plate-offer`, `*-think`, `*-yum`, `prop-*`, `sticker-bulb`, `sticker-check` |
| 현지 팁 | Tono «secreto de dentro»: detective, susurro, guiño | `mascot-magnifier`, `*-thumbs-up`, `*-face-wink`, `sticker-bubble-*`, `prop-magnifier` |
| Resumen | Las etiquetas apiladas y alguien satisfecho | `*-cheer`, `mascot-proud`, `sticker-label-*`, `sticker-note` |
| CTA | Guardar, seguir, fecha | `*-bow`, `*-wave`, `group-all-wave`, `group-bow-thanks`, `mascot-sign`, `mascot-calendar`, `sticker-bookmark`, `prop-calendar` |

## Necesidades por tema
| Tema | Sprites clave |
| --- | --- |
| Origen en Donostia | `bg-donostia`, `bg-la-concha`, `bg-basque-hills`, `group-suitcase`, `mascot-suitcase`, `prop-airplane`, `prop-txapela`, `prop-passport`, `prop-lighthouse`, `extra-amona` |
| Proceso de horneado | `bg-kitchen`, `prop-oven-*`, `prop-mixing-bowl`, `prop-cream-cheese`, `prop-eggs`, `prop-cake-tin`, `prop-parchment`, `prop-timer`, `*-mitts`, `*-spoon`, `group-bake-line`, `sticker-steam`, `sticker-flame` |
| Regalo y caja | `prop-box-*`, `prop-ribbon-bow`, `prop-shopping-bag`, `*-box-hold`, `*-box-give`, `mascot-box-peek`, `mascot-box-carry`, `group-box-carry`, `bg-apartment` |
| Envío en frío | `prop-cooler-box`, `prop-ice-pack`, `prop-truck`, `mascot-ice`, `sticker-snowflake`, `extra-courier` |
| Navidad | `bg-xmas-room`, `group-christmas`, `mascot-xmas`, `prop-xmas-tree`, `prop-wreath`, `prop-santa-hat`, `prop-presents` |
| Lanzamiento 16 dic | `group-launch-cheer`, `bg-launch-stage`, `mascot-popper`, `mascot-megaphone`, `mascot-calendar`, `prop-calendar`, `prop-alarm-clock`, `prop-confetti`, `*-phone` |
| B2B con cafés | `bg-cafe`, `bg-shopfront`, `group-handshake`, `extra-cafe-owner`, `extra-barista`, `prop-display-fridge`, `prop-chalkboard`, `prop-takeaway-cup`, `prop-laptop`, `prop-box-stack` |

## Inventario por personaje
Las 4 personas comparten las mismas listas, así un plano puede usar a cualquiera.

| Grupo | Sprites | Yuki | Patxi | Marc | Rafa |
| --- | --- | --- | --- | --- | --- |
| A · poses (cuerpo entero) | idle, talk, wave, point, idea, present, surprised, think, cheer, thumbs-up, worried, walk (de lado) | ola 1 | **ola 1 (#1)** | ola 1 | ola 1 |
| B · acciones con atrezo | plate, plate-offer, box-hold, box-give, yum, spoon, phone, sign, mitts, run (de lado), bow | ola 2 | **ola 1 (#5)** | ola 2 | ola 2 |
| Caras (busto) | face-smile, laugh, talk, wink, surprised, shocked, heart-eyes, star-eyes, happy-tears, sad, pout, sleepy | ola 3 | ola 2 | ola 3 | ola 3 |

**Mascota v2:** 6 hechas (idle, wave, happy, jump, surprised, heart-eyes) + `mascot-a` (talk, hat-lift, wink, point, think, shy, proud, sleepy, cry, run, sit) + `mascot-b` (sign, box-peek, box-carry, plate-sit, suitcase, calendar, popper, megaphone, magnifier, xmas, ice) = 28.

Las vistas de lado (walk, run, suitcase, truck, avión) miran a la derecha del espectador; a la izquierda se voltean con CSS. Señalar solo se dibuja hacia un lado por la misma razón.

## Resto del universo
- **Grupo (12):** all-wave, highfive, box-carry, plate-around, suitcase, mascot-on-head · bow-thanks, christmas, launch-cheer, selfie, handshake, bake-line.
- **Secundarios (8):** cafe-owner, barista, customer-a, customer-b, office, kid, amona, courier.
- **Atrezo (64):** regalo, envío, lanzamiento y Navidad (24) · obrador y horneado (20) · viaje, Donostia, Seúl y B2B (20).
- **Pegatinas y doodles (48):** efectos y anotaciones (24) · bocadillos vacíos, etiquetas, washi, polaroid y marco para la foto real de la tarta, cielo (24).
- **Fondos verticales 9:16 (12):** kitchen, cafe, seoul-night · seoul-day, apartment, shopfront · donostia, la-concha, basque-hills · xmas-room, plane-window, launch-stage.

Total: 26 hojas nuevas y 306 sprites, más los 6 de la mascota v2.

## Prioridad
1. **Ola 1 (9 hojas, antes del 16 dic):** lo que hace actuar al narrador y a la mascota, el atrezo de regalo y lanzamiento, los momentos de equipo para el CTA, tres fondos y las poses básicas del resto del equipo. Con ChatGPT gratis son unos 4 días (12–15 dic).
2. **Ola 2 (10 hojas):** caras de Patxi, mascota con temas (Navidad, caja, lanzamiento), horneado, fondos de Seúl y del País Vasco, efectos, segundo grupo y acciones del resto.
3. **Ola 3 (7 hojas):** caras del resto, atrezo de viaje y B2B, segunda hoja de pegatinas, fondos especiales y secundarios.

Criterio: primero lo que aparece en todos los reels (narrador, mascota, CTA) y luego lo de cada tema, según el calendario: lanzamiento y regalo esta semana, Navidad la siguiente y origen y B2B después.
