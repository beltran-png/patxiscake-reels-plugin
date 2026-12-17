# Patxiscake Reels · Guía de estilo (v0, borrador)

Referencias: dos reels de una cuenta coreana de consejos sobre Barcelona (noche/callejones y museos). Tomamos la **fórmula**, no el dibujo: el estilo es propio de Patxiscake.

## Formato
- Vertical 9:16, 1080×1920, 30 fps. Duración objetivo 45–75 s (las referencias rondan los 97–99 s).
- Animado, salvo la tarta real: siguiendo el consejo de Luis, la tarta y las porciones van como foto real recortada (`assets/refs/cake-*.jpg`) integrada en la animación. La única tarta dibujada es la mascota. *Confirmado.*
- Todo el vídeo se crea con código (HyperFrames). No se usan MCP ni generadores de vídeo en el proceso.

## Estructura narrativa (la fórmula)
1. **Gancho (0–3 s):** contradicción o promesa concreta («Picasso no, mejor estos 3…», «바스크 치즈케이크, 탄 게 아니에요»).
2. **Promesa de lista:** «알려줄게요» / «네 가지예요».
3. **Lista numerada (3–4 puntos):** cada punto con su icono de número, una etiqueta tipo pegatina y un dato concreto (precio, hora, lugar).
4. **Consejo local (현지 팁):** un detalle que solo sabe alguien de dentro.
5. **Resumen en lista:** las etiquetas de todos los puntos apiladas.
6. **CTA:** guardar/seguir, con un marcador amarillo. En campaña: «12월 16일 런칭 · 프로필 링크».

## Elementos visuales
- **Escenario:** fondo crema (#FFFAF1) con suelo de papel rasgado (#F4EADB). Las escenas de noche usan azul marino suave. Las escenas de Donostia o del mar usan azul claro y verde.
- **Personajes:** chibi de rotulador. Trazo marrón oscuro grueso y algo tembloroso, relleno plano con textura de cera suave, ojos de punto y mejillas rosadas.
  - Yuki: el más alto, pelo castaño oscuro de lado, toalla marrón al hombro, delantal gris.
  - Hyunseo «Patxi»: pelo negro con flequillo, gafas redondas lilas, delantal gris. Es el protagonista y narrador por defecto.
  - Marc: pelo castaño ondulado, barba corta, gafas redondas azuladas, delantal gris.
  - Rafa: pelo rizado oscuro, aros plateados, jersey de punto beige.
  - Mascota: una porción de tarta vasca con cara (equivalente a los gatos de la referencia). Pendiente de diseñar.
- **La tarta NUNCA sale quemada ni negra por arriba (regla del usuario, 13 dic 2026, «súper importante»):** la parte de arriba es **marroncita**, tostada dorada-caramelo (#B5732F–#8A5428). Usa `prop-slice.png`; no uses `prop-slice-original.png` (arriba negra). En SVG, la superficie va en marrón caramelo, nunca casi negra. No se dice «까맣게» ni «탄» en guiones nuevos.
- **Atrezo:** tarta entera tostada, porción con interior cremoso, cuchara de madera, caja negra PATXIS, horno, calendario, mapa, avión Seúl–Donostia.
- **Etiquetas:** rectángulos tipo pegatina en pastel (amarillo, rosa, menta, lila) con texto coreano pequeño, ligeramente girados.
- **Anotaciones:** círculos rojos, aspas y flechas a rotulador.

## Subtítulo principal
- Arriba, 1–4 palabras por golpe, sincronizado con la voz.
- Blanco con contorno negro grueso. La palabra clave va en naranja tostado (#F08A24) o rojo coral.
- Tipografía redonda y gruesa para coreano. Pendiente de validar con Hyunseo.

## Animación
- Movimientos sencillos: los objetos entran con pop y rebote, los personajes se balancean, las etiquetas caen girando y las escenas pasan con corte seco o barrido.
- Cambio de plano cada 1,5–3 s.

## Voz
- Entonación frase a frase: cada frase cierra con su punto y hay una pausa corta (~0,22 s) entre frases. Ritmo alto, pero nunca todas las frases en una sola tirada. Lo aplica `tools/make-voice.mjs` por defecto.
- ElevenLabs, voz coreana natural, cercana y con 요. Una única voz fija para todo el equipo (voice_id pendiente de elegir).

## Revisión antes de publicar
- Hyunseo revisa todo el coreano. Marc revisa el vídeo final.
- Solo cifras permitidas (doc «historia y material»): más de 2.000 tartas, Tumblbug 415 apoyos / 96 %, Wadiz 783 apoyos / 6.458 % / 5,0.
- Fecha de lanzamiento: **16 de diciembre de 2026** (el doc de Marc dice 14, desactualizado).
