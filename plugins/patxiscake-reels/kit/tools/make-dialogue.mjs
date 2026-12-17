#!/usr/bin/env node
// Voz de un reel con DIÁLOGO (varios personajes, una voz cada uno) con la API REST de ElevenLabs (sin MCP).
// Igual que make-voice.mjs, la VOZ MARCA EL RITMO DEL VÍDEO, pero cada frase se pide por separado con la voz
// de su personaje.
//
// Uso (desde patxis-reels/):   node tools/make-dialogue.mjs reels/04-pachi-atrapado-ep1
//
// cues.json:
//   "speakers": { "<who>": { "voice_id", "speed", "stability", "style" } }
//   "gap": pausa por defecto entre frases (s)
//   cada cue: { id, scene, who, text, say, gap?, sfx? }   ("gap" = pausa ANTES de esa frase: pausas cómicas)
//
// 1. Pide cada frase a /v1/text-to-speech/{voice_id}/with-timestamps y la guarda en voice/lines/<id>.mp3
//    (se reutiliza si no cambian texto, voz ni ajustes: no gasta créditos).
// 2. Recorta cada frase al primer y último carácter hablado, iguala el volumen (loudnorm) y las une con sus pausas.
//    Resultado: <reel>/assets/voice/voice.mp3
// 3. Reescribe tiempos en cues.json, index.html (escenas, <audio>, SFX), compositions/captions.html y el bloque
//    /*CUES:START*/ … /*CUES:END*/ de cada escena (T = inicio local de cada frase, E = fin local, D = duración).
import { createHash } from "node:crypto";
import { apiKey as ownKey } from "./elevenlabs-key.mjs";
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const reel = resolve(process.argv[2] || "reels/04-pachi-atrapado-ep1");
const MODEL = "eleven_multilingual_v2";
const PAD = 0.04;
const TAIL = 1.6;

function apiKey() {
  return ownKey(ROOT); // siempre TU clave: ver tools/elevenlabs-key.mjs
}

function bin(name) {
  const env = process.env[`HYPERFRAMES_${name.toUpperCase()}_PATH`];
  const app = join(process.env.HOME, `Library/Application Support/HyperFrames/runtimes/ffmpeg-darwin-arm64-9dd1cbbf09e1/${name}`);
  for (const c of [env, app, name].filter(Boolean)) {
    try { execFileSync(c, ["-version"], { stdio: "ignore" }); return c; } catch {}
  }
  console.error(`No encuentro ${name}.`);
  process.exit(1);
}

const r3 = (x) => Math.round(x * 1000) / 1000;

async function main() {
  const cuesFile = join(reel, "voice/cues.json");
  const data = JSON.parse(readFileSync(cuesFile, "utf8"));
  const cues = data.cues;
  const GAP = data.gap ?? 0.16;
  const linesDir = join(reel, "voice/lines");
  const voiceDir = join(reel, "assets/voice");
  mkdirSync(linesDir, { recursive: true });
  mkdirSync(voiceDir, { recursive: true });
  const ffmpeg = bin("ffmpeg"), ffprobe = bin("ffprobe");
  const dur = (f) => parseFloat(execFileSync(ffprobe, ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString());

  // 1a. "single_take": true (un solo personaje, p. ej. un narrador) → TODAS las frases en UNA toma, para que
  //     la entonación enlace de una frase a otra. Se respetan las pausas naturales, limitadas a "max_gap" s.
  //     "runs": true (diálogos) → cada tanda de frases SEGUIDAS del mismo personaje va en una toma
  //     (voice/lines/run-<id>.mp3), normalizada aparte; un "gap" explícito en una frase corta la tanda.
  let spent = 0;
  const groups = [];
  if (data.single_take) groups.push({ list: cues, name: "take", norm: false });
  else if (data.runs) {
    for (const c of cues) {
      const g = groups[groups.length - 1];
      if (g && g.list[0].who === c.who && c.gap === undefined) g.list.push(c);
      else groups.push({ list: [c], name: `run-${c.id}`, norm: true });
    }
    for (let i = groups.length - 1; i >= 0; i--) if (groups[i].list.length < 2) groups.splice(i, 1);
  }
  for (const { list, name, norm } of groups) {
    const sp = data.speakers[list[0].who];
    const settings = { stability: sp.stability ?? 0.45, similarity_boost: 0.75, style: sp.style ?? 0.4, use_speaker_boost: true, speed: sp.speed ?? 1.1 };
    let text = "";
    const spans = list.map((c) => {
      const t = c.say.trim(); const o = text.length ? text.length + 1 : 0;
      text += (text.length ? " " : "") + t; return [o, o + t.length];
    });
    const hash = createHash("sha1").update(JSON.stringify([sp.voice_id, MODEL, settings, text])).digest("hex");
    const mp3 = join(linesDir, `${name}.mp3`), js = join(linesDir, `${name}.json`);
    let take = existsSync(js) ? JSON.parse(readFileSync(js, "utf8")) : null;
    if (!take || take.hash !== hash || !existsSync(mp3)) {
      const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${sp.voice_id}/with-timestamps?output_format=mp3_44100_128`, {
        method: "POST",
        headers: { "xi-api-key": apiKey(), "Content-Type": "application/json" },
        body: JSON.stringify({ text, model_id: MODEL, voice_settings: settings }),
      });
      if (!res.ok) { console.error(`✗ ${name} HTTP ${res.status} ${await res.text()}`); process.exit(1); }
      const j = await res.json();
      writeFileSync(mp3, Buffer.from(j.audio_base64, "base64"));
      take = { hash, text, alignment: j.alignment };
      writeFileSync(js, JSON.stringify(take) + "\n");
      spent += text.length;
      console.log(`✓ ${name} nueva (${list[0].who}, ${list.length} frases)`);
    }
    // en tandas de diálogo, cada toma se iguala de volumen entera (así no cambia de una frase a otra)
    const src = norm ? join(linesDir, `${name}.norm.wav`) : mp3;
    if (norm) execFileSync(ffmpeg, ["-v", "error", "-y", "-i", mp3, "-af", "loudnorm=I=-15:TP=-1.5:LRA=9", "-ar", "44100", "-ac", "1", src]);
    const A = take.alignment, total0 = dur(mp3);
    list.forEach((c, i) => {
      let st = Infinity, en = 0;
      for (let k = spans[i][0]; k < spans[i][1]; k++) {
        if (!A.characters[k] || /[\s,.!?·…~]/.test(A.characters[k])) continue;
        st = Math.min(st, A.character_start_times_seconds[k]);
        en = Math.max(en, A.character_end_times_seconds[k]);
      }
      c._seg = [Math.max(0, st - PAD), Math.min(total0, en + PAD + 0.06)];
      c._src = src;
    });
    list.forEach((c, i) => {
      if (i === 0) return;
      const natural = Math.max(0, c._seg[0] - list[i - 1]._seg[1]);
      c._pre = c.gap ?? Math.min(Math.max(natural, 0.06), data.max_gap ?? 0.3);
    });
  }
  // 1b. una toma por frase
  for (const c of cues.filter((x) => !x._src)) {
    const sp = data.speakers[c.who];
    if (!sp) { console.error(`✗ ${c.id}: personaje sin voz "${c.who}"`); process.exit(1); }
    const settings = { stability: sp.stability ?? 0.45, similarity_boost: 0.75, style: sp.style ?? 0.4, use_speaker_boost: true, speed: sp.speed ?? 1.1 };
    const text = c.say.trim();
    const hash = createHash("sha1").update(JSON.stringify([sp.voice_id, MODEL, settings, text])).digest("hex");
    const mp3 = join(linesDir, `${c.id}.mp3`), js = join(linesDir, `${c.id}.json`);
    let take = existsSync(js) ? JSON.parse(readFileSync(js, "utf8")) : null;
    if (!take || take.hash !== hash || !existsSync(mp3)) {
      const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${sp.voice_id}/with-timestamps?output_format=mp3_44100_128`, {
        method: "POST",
        headers: { "xi-api-key": apiKey(), "Content-Type": "application/json" },
        body: JSON.stringify({ text, model_id: MODEL, voice_settings: settings }),
      });
      if (!res.ok) { console.error(`✗ ${c.id} HTTP ${res.status} ${await res.text()}`); process.exit(1); }
      const j = await res.json();
      writeFileSync(mp3, Buffer.from(j.audio_base64, "base64"));
      take = { hash, text, alignment: j.alignment };
      writeFileSync(js, JSON.stringify(take) + "\n");
      spent += text.length;
      console.log(`✓ ${c.id} (${c.who}) nueva`);
    }
    const A = take.alignment;
    let s = Infinity, e = 0;
    for (let i = 0; i < A.characters.length; i++) {
      if (/[\s,.!?·…~]/.test(A.characters[i])) continue;
      s = Math.min(s, A.character_start_times_seconds[i]);
      e = Math.max(e, A.character_end_times_seconds[i]);
    }
    c._seg = [Math.max(0, s - PAD), Math.min(dur(mp3), e + PAD + 0.06)];
  }
  console.log(spent ? `Créditos: ~${spent} caracteres` : "= todas las tomas reutilizadas (sin gasto)");

  // 2. recortar, igualar volumen y unir con pausas
  const outMp3 = join(voiceDir, "voice.mp3");
  // cada parte se escribe aparte para conocer su duración exacta
  const tmp = join(linesDir, "_cut");
  mkdirSync(tmp, { recursive: true });
  let t = 0;
  const list = [];
  cues.forEach((c, i) => {
    // "atempo" en cues.json acelera la voz (y sus pausas) sin cambiar el tono; p. ej. 1.08
    const ATEMPO = data.atempo ?? 1;
    const pre = i === 0 ? 0 : (c._pre ?? c.gap ?? GAP) / ATEMPO;
    const f = join(tmp, `${c.id}.wav`);
    execFileSync(ffmpeg, ["-v", "error", "-y", "-i", c._src || join(linesDir, `${c.id}.mp3`), "-af",
      `atrim=start=${c._seg[0].toFixed(3)}:end=${c._seg[1].toFixed(3)},asetpts=PTS-STARTPTS,${c._src ? "" : "loudnorm=I=-15:TP=-1.5:LRA=9,"}aresample=44100${ATEMPO !== 1 ? `,atempo=${ATEMPO}` : ""},afade=t=in:d=0.015,areverse,afade=t=in:d=0.03,areverse${pre > 0 ? `,adelay=${Math.round(pre * 1000)}:all=1` : ""}`,
      "-ac", "1", "-ar", "44100", f]);
    const len = dur(f);
    c.start = r3(t + pre);
    t += len;
    c.speech_end = r3(t);
    list.push(`file '${f}'`);
  });
  writeFileSync(join(tmp, "list.txt"), list.join("\n"));
  execFileSync(ffmpeg, ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(tmp, "list.txt"),
    ...(data.single_take ? ["-af", "loudnorm=I=-15:TP=-1.5:LRA=11"] : []), "-ar", "44100", "-b:a", "160k", outMp3]);
  const total = dur(outMp3);
  cues.forEach((c, i) => { c.end = r3(i < cues.length - 1 ? cues[i + 1].start : total + (data.tail ?? TAIL)); delete c._seg; delete c._src; delete c._pre; });
  const D_ALL = r3(cues.at(-1).end);
  data.duration = D_ALL;
  writeFileSync(cuesFile, JSON.stringify(data, null, 2) + "\n");

  // 3. escenas
  const scenes = [];
  for (const c of cues) {
    if (!scenes.length || scenes.at(-1).id !== c.scene) scenes.push({ id: c.scene, cues: [] });
    scenes.at(-1).cues.push(c);
  }
  scenes.forEach((s, i) => {
    const c0 = s.cues[0];
    // las pausas largas se quedan en la escena anterior, salvo que la frase pida "lead" (p. ej. un timbre antes de hablar)
    s.start = i === 0 ? 0 : r3(c0.start - (c0.lead ?? Math.min(c0.gap ?? GAP, 0.12)));
    s.end = i < scenes.length - 1 ? null : D_ALL;
  });
  scenes.forEach((s, i) => { if (s.end === null) s.end = scenes[i + 1].start; });

  const idx = join(reel, "index.html");
  let html = readFileSync(idx, "utf8");
  const setTime = (h, id, start, d) =>
    h.replace(new RegExp(`(<div[^>]*?\\bid="${id}"[\\s\\S]*?)data-start="[^"]*"([\\s\\S]*?)data-duration="[^"]*"`),
      `$1data-start="${r3(start)}"$2data-duration="${r3(d)}"`);
  html = html.replace(/(id="root"[\s\S]*?data-duration=")[^"]*"/, `$1${D_ALL}"`);
  for (const id of ["stage", "captions"]) html = setTime(html, id, 0, D_ALL);
  for (const s of scenes) html = setTime(html, s.id, s.start, s.end - s.start);
  html = html.replace(/<!-- VOICE:START[\s\S]*?VOICE:END -->/,
    `<!-- VOICE:START (generado por tools/make-dialogue.mjs) -->\n      <audio id="voice" class="clip" src="assets/voice/voice.mp3" data-start="0" data-duration="${r3(total)}" data-track-index="3" data-volume="1"></audio>\n      <!-- VOICE:END -->`);
  writeFileSync(idx, html);

  const capFile = join(reel, "compositions/captions.html");
  if (existsSync(capFile)) {
    let cap = readFileSync(capFile, "utf8");
    cues.forEach((c, i) => {
      const s = c.start, e = i < cues.length - 1 ? cues[i + 1].start : D_ALL;
      cap = setTime(cap, c.id, s, e - s);
    });
    writeFileSync(capFile, cap);
  }

  for (const s of scenes) {
    const f = join(reel, `compositions/${s.id}.html`);
    if (!existsSync(f)) continue;
    const T = Object.fromEntries(s.cues.map((c) => [c.id, r3(c.start - s.start)]));
    const E = Object.fromEntries(s.cues.map((c) => [c.id, r3(c.speech_end - s.start)]));
    const block = `/*CUES:START (generado por tools/make-dialogue.mjs) */\n    const T = ${JSON.stringify(T)};\n    const E = ${JSON.stringify(E)};\n    const D = ${r3(s.end - s.start)};\n    /*CUES:END*/`;
    writeFileSync(f, readFileSync(f, "utf8").replace(/\/\*CUES:START[\s\S]*?\/\*CUES:END\*\//, block));
  }

  // SFX
  const sfxTags = [], lanes = [], fileDur = {};
  let n = 0;
  for (const c of cues) {
    for (const [name, off] of c.sfx || []) {
      const f = join(reel, `assets/sfx/${name}.mp3`);
      if (!existsSync(f)) { console.warn(`! falta assets/sfx/${name}.mp3`); continue; }
      fileDur[name] ??= dur(f);
      const start = r3(Math.max(0, c.start + off + 1 / 30));
      const d = r3(Math.min(fileDur[name], D_ALL - start));
      if (d <= 0.05) continue;
      let lane = lanes.findIndex((end) => end <= start);
      if (lane < 0) { lanes.push(0); lane = lanes.length - 1; }
      lanes[lane] = start + d;
      const vol = (data.sfx_volume || {})[name] ?? 0.45;
      sfxTags.push(`      <audio id="sfx-${String(++n).padStart(2, "0")}" class="clip" src="assets/sfx/${name}.mp3" data-start="${start}" data-duration="${d}" data-track-index="${5 + lane}" data-volume="${vol}"></audio>`);
    }
  }
  html = readFileSync(idx, "utf8");
  const sfxBlock = `<!-- SFX:START (generado por tools/make-dialogue.mjs) -->\n${sfxTags.join("\n")}\n      <!-- SFX:END -->`;
  html = /<!-- SFX:START[\s\S]*?SFX:END -->/.test(html)
    ? html.replace(/<!-- SFX:START[\s\S]*?SFX:END -->/, sfxBlock)
    : html.replace(/(<!-- VOICE:END -->)/, `$1\n      ${sfxBlock}`);
  // música por tramos: cues.json → "music": [{ id, src, from, off, to, vol }] (to = null: hasta el final)
  const musTags = [];
  const cueStart = (id) => { const c = cues.find((x) => x.id === id); return c.start - (c.lead ?? Math.min(c.gap ?? GAP, 0.12)); };
  for (const m of data.music || []) {
    const st = Math.max(0, cueStart(m.from) - (m.lead ?? 0));
    const en = m.to ? cueStart(m.to) : D_ALL;
    const len = en - st;
    const src = join(reel, `assets/music/${m.src}`);
    if (!existsSync(src) || len <= 0.2) { console.warn(`! música ${m.id} sin archivo o sin tramo`); continue; }
    const out = join(reel, `assets/music/_${m.id}.mp3`);
    const fo = Math.min(0.5, len / 4);
    execFileSync(ffmpeg, ["-v", "error", "-y", "-ss", String(m.off || 0), "-i", src, "-t", len.toFixed(3), "-af",
      `afade=t=in:d=0.06,afade=t=out:st=${(len - fo).toFixed(3)}:d=${fo.toFixed(3)}`, "-ar", "44100", "-b:a", "160k", out]);
    const d = Math.min(len, dur(out));
    musTags.push(`      <audio id="${m.id}" class="clip" src="assets/music/_${m.id}.mp3" data-start="${r3(st)}" data-duration="${r3(d)}" data-track-index="4" data-volume="${m.vol ?? 0.25}"></audio>`);
  }
  const musBlock = `<!-- MUSIC:START (generado por tools/make-dialogue.mjs) -->\n${musTags.join("\n")}\n      <!-- MUSIC:END -->`;
  html = /<!-- MUSIC:START[\s\S]*?MUSIC:END -->/.test(html)
    ? html.replace(/<!-- MUSIC:START[\s\S]*?MUSIC:END -->/, musBlock)
    : html.replace(/(<!-- VOICE:END -->)/, `$1\n      ${musBlock}`);
  writeFileSync(idx, html);

  console.log(`Efectos: ${sfxTags.length} en ${lanes.length} pistas`);
  console.log(`Voz: ${r3(total)} s · vídeo: ${D_ALL} s · ${cues.length} frases · ${scenes.length} escenas`);
  for (const s of scenes) console.log(`  ${s.id.padEnd(8)} ${s.start.toFixed(2)}–${s.end.toFixed(2)} s`);
}

main();
