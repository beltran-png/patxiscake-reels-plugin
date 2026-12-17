# Reglas de los reels de Patxiscake

Son decisiones del equipo. Si chocan con otra guía, mandan estas. La guía visual completa está en `STYLE.md` de la carpeta de trabajo, y el contexto de marca en `docs/`.

## Marca y datos
- **Lanzamiento: 16 de diciembre de 2026 (KST)**, venta hasta el 20. Si una fuente dice 14, está desactualizada. CTA: «12월 16일 판매 오픈» + «팔로우하고 프로필 링크에서 만나요» (enlace en la bio).
- **Solo cifras permitidas:** más de 2.000 tartas; Tumblbug: 415 apoyos / 96 %; Wadiz: 783 apoyos / 6.458 % / 5,0. No te inventes datos.
- Se publica **solo en Instagram** (programar con Meta Business Suite).
- Hyunseo revisa todo el coreano y Marc el vídeo final. Indica «coreano pendiente de Hyunseo» en la entrega.

## Personajes
- Foto de grupo: Yuki a la izquierda (el más alto, toalla al hombro), Hyunseo «Patxi» en el centro (gafas redondas lilas) y Marc a la derecha (barba, gafas redondas azuladas). Rafa: pelo rizado y aros, con el mismo tono de piel que Marc.
- Alturas: Yuki = Rafa (1.0), Patxi = Marc (0.92), mascota 0.62. Todos llevan parte de arriba negra y delantal gris oscuro.
- Mascota: porción de tarta vasca con txapela (sprites `cake-*`).

## Imagen
- **100 % animado y hecho con código HyperFrames.** No se usan clips reales, ni generadores de vídeo, ni conectores en el montaje de cada vídeo.
- **La tarta NUNCA sale quemada ni negra por arriba:** la parte de arriba es marroncita, dorada caramelo (#B5732F–#8A5428). Usa `prop-slice.png`, nunca `prop-slice-original.png`. No digas «탄» ni «까맣게».
- **Fondos ilustrados según la escena** (`assets/bg/`, `assets/backgrounds/`) con un velo crema suave. No uses siempre el mismo plató blanco. Los brillos y rayos son redondos y se desvanecen, nunca un cuadrado visible.
- **Sin amontonar:** cada elemento tiene su espacio; nada de sellos encima de carteles ni objetos sobre caras.
- **Zonas seguras de Reels:** nada importante en la franja de abajo (botones y descripción) ni pegado al borde de arriba. El subtítulo va en el tercio superior.
- Personajes vivos: cambia poses y expresiones, no solo hagas saltar la imagen fija. Pegatinas y garabatos con estilo de rotulador (fuente Gaegu).
- **Dinámico:** corta o mueve algo cada ~2 s (punch-in, deriva del fondo, cámara, transiciones). La apertura y el final, rápidos.

## Voz y sonido
- **Narradora única:** Aria, femenina, joven y mona, coreana nativa (`O2KReOFLpoR65nz6C9Se`). Cuenta la historia en tono cálido, acogedor y cercano («이 사람은 빠치예요»). Los personajes no hablan; la narradora cuenta lo que dicen.
- **Una sola toma** para toda la narración (`"single_take": true`, pausas ≤0,24 s), para que la entonación enlace. Ritmo: `speed` 1.1 + `atempo` 1.12. Cada frase cierra con su entonación; usa ?, ! y … para dar vida.
- La narradora nunca suelta interjecciones como «올레», «야호» o «유후». El confeti, como mucho en un momento.
- **Sin música** en los reels narrados: solo efectos, bien audibles (volúmenes 0,45–0,7). Bajo un gancho intrigante va un riser real (`sfx/riser.mp3`, sin tonos).
- Mínimo **30 s** y unas 15–17 frases. Comprueba la duración después de `make-dialogue.mjs` y, si no llega, añade frases.

## Serie «빠치가 스페인에 갇혔어요» (Patxi atrapado)
- Patxi (Hyunseo) está atrapado en España y viaja por etapas de Bilbao a Seúl. Los amigos le esperan en Seúl. Sin fecha límite: el lanzamiento sale sin él.
- Regla única en pantalla: **cada comentario = avanza (+2 km), cada seguidor nuevo = retrocede (−1 km)**. Sin equipos ni bandos. De vez en cuando: «si este vídeo llega a 1.000 comentarios, Patxi consigue billete de avión».
- Cada episodio parte del recuento del anterior. Pide a la persona los comentarios y los seguidores nuevos reales; no los inventes. EP.2 acabó en +7 km, con 9.993 km por delante.
- Excepción a la narradora única: aquí cada personaje tiene su voz (ver `speakers` en `examples/27-pachi-atrapado-ep2/voice/cues.json`). Todos los chicos tienen voces distintas y ninguna muy grave; la mascota tiene una voz femenina muy mona. Diálogos con `"runs": true`. Aquí sí hay música según el momento (`assets/music/`).

## Antes de entregar
- Revisión completa: escucha **todo** el audio (transcripción comparada con el guion, volumen cada 0,5 s, sin huecos) y mira **todos** los fotogramas (cada 0,5 s). Usa `tools/review_render.py`. Di qué has revisado.
- Copia el render final a `videos terminados/`. En `renders/` se guardan todas las versiones.
