#!/usr/bin/env node
// Sincroniza los subtítulos de un reel con su voice/cues.json.
// Reescribe data-start / data-duration de cada <div id="cNN" ...> en compositions/captions.html.
// Uso (desde la carpeta del reel):  node ../../tools/apply-cues.mjs
// Con la voz de ElevenLabs: genera el audio con /v1/text-to-speech/{voice_id}/with-timestamps,
// ajusta start/end de cada cue con los tiempos de los caracteres y vuelve a ejecutar este script.
import { readFileSync, writeFileSync } from "node:fs";

const dir = process.argv[2] || ".";
const { cues } = JSON.parse(readFileSync(`${dir}/voice/cues.json`, "utf8"));
const file = `${dir}/compositions/captions.html`;
let html = readFileSync(file, "utf8");
let n = 0;
for (const c of cues) {
  const re = new RegExp(`(<div[^>]*\\bid="${c.id}"[^>]*?)data-start="[^"]*"([^>]*?)data-duration="[^"]*"`);
  if (!re.test(html)) { console.warn(`! ${c.id} no está en captions.html`); continue; }
  const dur = Math.max(0.1, +(c.end - c.start).toFixed(2));
  html = html.replace(re, `$1data-start="${c.start}"$2data-duration="${dur}"`);
  n++;
}
writeFileSync(file, html);
console.log(`${n} subtítulos sincronizados`);
