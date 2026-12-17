#!/usr/bin/env node
// Voz de un reel con la API REST de ElevenLabs (sin MCP). La VOZ MARCA EL RITMO DEL VÍDEO.
//
// Uso (desde patxis-reels/):   node tools/make-voice.mjs reels/01-tan-ge-anieyo
//
// 1. Junta todas las frases ("say") de <reel>/voice/cues.json en UNA sola toma. Cada frase conserva su punto
//    final, así cierra con su propia entonación (regla del equipo: en coreano cada frase se distingue),
//    y la pide a /v1/text-to-speech/{voice_id}/with-timestamps (audio + tiempo de cada carácter).
// 2. Con ffmpeg quita los silencios entre frases (quedan GAP s: pausa corta, ritmo alto pero frase a frase) y acelera un poco más con atempo,
//    sin cambiar el tono. Resultado: <reel>/assets/voice/voice.mp3
// 3. Recalcula start/end de cada subtítulo y los guarda en cues.json.
// 4. Recoloca el vídeo entero según la voz:
//    - index.html: duración total, inicio y duración de cada escena y la etiqueta <audio>;
//    - compositions/captions.html: tiempos de cada subtítulo;
//    - cada escena: el bloque /*CUES:START*/ … /*CUES:END*/ con T (inicio local de cada frase) y D (duración).
//    Las animaciones de las escenas usan T.cNN, así que siguen a la voz.
// 5. Efectos de sonido: cada frase lleva en cues.json "sfx": [[nombre, segundos desde su inicio]].
//    Se escriben como <audio> en index.html, entre <!-- SFX:START --> y <!-- SFX:END -->, con los archivos de assets/sfx/.
// Si la frase, la voz y los ajustes no cambian, reutiliza la toma guardada (no gasta créditos).
//
// API key: SIEMPRE la tuya (variable ELEVENLABS_API_KEY o .env de tu carpeta de trabajo). Ver elevenlabs-key.mjs.
import { createHash } from "node:crypto";
import { apiKey as ownKey } from "./elevenlabs-key.mjs";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const reel = resolve(process.argv[2] || "reels/01-tan-ge-anieyo");
const MODEL = "eleven_multilingual_v2";
// Ritmo por defecto; cada reel lo puede cambiar en cues.json → "pace": { "speed", "atempo", "gap", "stability", "style", "sentences" }
// Estándar del equipo: speed 1.12, pausa 0,22 s y frases con punto (sentences: true). sentences:false = todo de corrido.
const PACE_DEFAULT = { speed: 1.12, atempo: 1.0, gap: 0.22, stability: 0.45, style: 0.4, sentences: true };
const PAD = 0.03;      // margen antes y después de cada frase al recortar (s)
const TAIL = 1.4;      // el último plano (CTA) se queda en pantalla tras la última palabra (s)

function apiKey() {
  return ownKey(ROOT); // siempre TU clave: ver tools/elevenlabs-key.mjs
}

function bin(name) {
  const env = process.env[`HYPERFRAMES_${name.toUpperCase()}_PATH`];
  const app = join(process.env.HOME, `Library/Application Support/HyperFrames/runtimes/ffmpeg-darwin-arm64-9dd1cbbf09e1/${name}`);
  for (const c of [env, app, name].filter(Boolean)) {
    try { execFileSync(c, ["-version"], { stdio: "ignore" }); return c; } catch {}
  }
  console.error(`No encuentro ${name} (instala ffmpeg o la app HyperFrames).`);
  process.exit(1);
}

const r3 = (x) => Math.round(x * 1000) / 1000;

async function main() {
  const cuesFile = join(reel, "voice/cues.json");
  const data = JSON.parse(readFileSync(cuesFile, "utf8"));
  const cues = data.cues;
  const pace = { ...PACE_DEFAULT, ...(data.pace || {}) };
  const SETTINGS = { stability: pace.stability, similarity_boost: 0.75, style: pace.style, use_speaker_boost: true, speed: pace.speed };
  const ATEMPO = pace.atempo, GAP = pace.gap;
  const voiceDir = join(reel, "assets/voice");
  mkdirSync(voiceDir, { recursive: true });

  // texto de la toma. Con pace.sentences=true se deja el punto final para que cada frase cierre
  // con su entonación (lo que pide el oído coreano); sin él, el punto pasa a coma (todo de corrido).
  let text = "";
  const spans = cues.map((c) => {
    const s = pace.sentences !== false ? c.say.trim() : c.say.trim().replace(/\.$/, ",");
    const o = text.length ? text.length + 1 : 0;
    text += (text.length ? " " : "") + s;
    return [o, o + s.length];
  });

  const rawMp3 = join(voiceDir, "take-raw.mp3");
  const alignFile = join(reel, "voice/alignment.json");
  const hash = createHash("sha1").update(JSON.stringify([data.voice_id, MODEL, SETTINGS, text])).digest("hex");
  let take = existsSync(alignFile) ? JSON.parse(readFileSync(alignFile, "utf8")) : null;
  if (!take || take.hash !== hash || !existsSync(rawMp3)) {
    const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${data.voice_id}/with-timestamps?output_format=mp3_44100_128`, {
      method: "POST",
      headers: { "xi-api-key": apiKey(), "Content-Type": "application/json" },
      body: JSON.stringify({ text, model_id: MODEL, voice_settings: SETTINGS }),
    });
    if (!res.ok) { console.error(`✗ HTTP ${res.status} ${await res.text()}`); process.exit(1); }
    const j = await res.json();
    writeFileSync(rawMp3, Buffer.from(j.audio_base64, "base64"));
    take = { hash, text, alignment: j.alignment };
    writeFileSync(alignFile, JSON.stringify(take) + "\n");
    console.log(`✓ toma nueva: ${text.length} caracteres gastados`);
  } else console.log("= toma reutilizada (sin gasto)");

  // tiempos de cada frase en la toma original
  const A = take.alignment;
  const seg = spans.map(([a, b]) => {
    let s = Infinity, e = 0;
    for (let i = a; i < b; i++) {
      if (!A.characters[i] || /[\s,.!?·]/.test(A.characters[i])) continue; // la puntuación no cuenta: así se recorta su pausa
      s = Math.min(s, A.character_start_times_seconds[i]);
      e = Math.max(e, A.character_end_times_seconds[i]);
    }
    return [Math.max(0, s - PAD), e + PAD];
  });

  // recortar cada frase, unirlas con GAP de silencio y acelerar con atempo
  const ffmpeg = bin("ffmpeg"), ffprobe = bin("ffprobe");
  const parts = seg.map(([s, e], i) =>
    `[0:a]atrim=start=${s.toFixed(3)}:end=${e.toFixed(3)},asetpts=PTS-STARTPTS${i < seg.length - 1 ? `,apad=pad_dur=${GAP}` : ""}[s${i}]`);
  const filter = `${parts.join(";")};${seg.map((_, i) => `[s${i}]`).join("")}concat=n=${seg.length}:v=0:a=1${ATEMPO !== 1 ? `,atempo=${ATEMPO}` : ""}[out]`;
  const outMp3 = join(voiceDir, "voice.mp3");
  execFileSync(ffmpeg, ["-v", "error", "-y", "-i", rawMp3, "-filter_complex", filter, "-map", "[out]", "-ar", "44100", "-b:a", "160k", outMp3]);
  const total = parseFloat(execFileSync(ffprobe, ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", outMp3]).toString());

  // nuevos tiempos: cada subtítulo empieza con su frase y dura hasta la siguiente
  let t = 0;
  cues.forEach((c, i) => {
    const len = (seg[i][1] - seg[i][0] + (i < seg.length - 1 ? GAP : 0)) / ATEMPO;
    c.start = r3(t);
    t += len;
    c.end = r3(i < cues.length - 1 ? t : t + TAIL);
  });
  const dur = r3(cues.at(-1).end);
  data.duration = dur;
  writeFileSync(cuesFile, JSON.stringify(data, null, 2) + "\n");

  // escenas: empiezan en su primera frase
  const scenes = [];
  for (const c of cues) {
    if (!scenes.length || scenes.at(-1).id !== c.scene) scenes.push({ id: c.scene, start: c.start, cues: [] });
    scenes.at(-1).cues.push(c);
  }
  scenes.forEach((s, i) => { s.end = i < scenes.length - 1 ? scenes[i + 1].start : dur; });

  // index.html
  const idx = join(reel, "index.html");
  let html = readFileSync(idx, "utf8");
  const setTime = (h, id, start, d) =>
    h.replace(new RegExp(`(<div[^>]*?\\bid="${id}"[\\s\\S]*?)data-start="[^"]*"([\\s\\S]*?)data-duration="[^"]*"`),
      `$1data-start="${r3(start)}"$2data-duration="${r3(d)}"`);
  html = html.replace(/(id="root"[\s\S]*?data-duration=")[^"]*"/, `$1${dur}"`);
  for (const id of ["stage", "captions"]) html = setTime(html, id, 0, dur);
  for (const s of scenes) html = setTime(html, s.id, s.start, s.end - s.start);
  html = html.replace(/<!-- VOICE:START[\s\S]*?VOICE:END -->/,
    `<!-- VOICE:START (generado por tools/make-voice.mjs) -->\n      <audio id="voice" class="clip" src="assets/voice/voice.mp3" data-start="0" data-duration="${r3(total)}" data-track-index="3" data-volume="1"></audio>\n      <!-- VOICE:END -->`);
  writeFileSync(idx, html);

  // subtítulos
  const capFile = join(reel, "compositions/captions.html");
  let cap = readFileSync(capFile, "utf8");
  for (const c of cues) cap = setTime(cap, c.id, c.start, c.end - c.start);
  writeFileSync(capFile, cap);

  // tiempos locales en cada escena
  for (const s of scenes) {
    const f = join(reel, `compositions/${s.id}.html`);
    if (!existsSync(f)) continue;
    const T = Object.fromEntries(s.cues.map((c) => [c.id, r3(c.start - s.start)]));
    const block = `/*CUES:START (generado por tools/make-voice.mjs) */\n    const T = ${JSON.stringify(T)};\n    const D = ${r3(s.end - s.start)};\n    /*CUES:END*/`;
    writeFileSync(f, readFileSync(f, "utf8").replace(/\/\*CUES:START[\s\S]*?\/\*CUES:END\*\//, block));
  }

  // efectos de sonido anclados a las frases (el pico cae un fotograma después de la imagen)
  const sfxTags = [];
  const lanes = [];
  const fileDur = {};
  let n = 0;
  for (const c of cues) {
    for (const [name, off] of c.sfx || []) {
      const f = join(reel, `assets/sfx/${name}.mp3`);
      if (!existsSync(f)) { console.warn(`! falta assets/sfx/${name}.mp3`); continue; }
      fileDur[name] ??= parseFloat(execFileSync(ffprobe, ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString());
      const start = r3(Math.max(0, c.start + off + 1 / 30));
      const d = r3(Math.min(fileDur[name], dur - start));
      if (d <= 0.05) continue;
      let lane = lanes.findIndex((end) => end <= start);
      if (lane < 0) { lanes.push(0); lane = lanes.length - 1; }
      lanes[lane] = start + d;
      const vol = (data.sfx_volume || {})[name] ?? 0.35;
      sfxTags.push(`      <audio id="sfx-${String(++n).padStart(2, "0")}" class="clip" src="assets/sfx/${name}.mp3" data-start="${start}" data-duration="${d}" data-track-index="${4 + lane}" data-volume="${vol}"></audio>`);
    }
  }
  html = readFileSync(idx, "utf8");
  const sfxBlock = `<!-- SFX:START (generado por tools/make-voice.mjs) -->\n${sfxTags.join("\n")}\n      <!-- SFX:END -->`;
  html = /<!-- SFX:START[\s\S]*?SFX:END -->/.test(html)
    ? html.replace(/<!-- SFX:START[\s\S]*?SFX:END -->/, sfxBlock)
    : html.replace(/(<!-- VOICE:END -->)/, `$1\n      ${sfxBlock}`);
  writeFileSync(idx, html);

  console.log(`Efectos: ${sfxTags.length} en ${lanes.length} pistas`);
  console.log(`Voz: ${r3(total)} s · vídeo: ${dur} s · ${cues.length} frases · ${scenes.length} escenas`);
  for (const s of scenes) console.log(`  ${s.id.padEnd(8)} ${s.start.toFixed(2)}–${s.end.toFixed(2)} s`);
}

main();
