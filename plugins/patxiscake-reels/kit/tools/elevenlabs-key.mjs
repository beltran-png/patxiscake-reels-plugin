// Clave de ElevenLabs: SIEMPRE la de la persona que genera el vídeo, nunca una compartida.
//
// De dónde sale (en este orden):
//   1. la variable de entorno ELEVENLABS_API_KEY
//   2. el archivo .env de TU carpeta de trabajo (la que crea tools/init_workspace.sh), línea ELEVENLABS_API_KEY=...
//
// Se niega a funcionar si:
//   - no hay clave (no hay plan B ni clave por defecto: el plugin no lleva ninguna);
//   - se ejecuta desde dentro del plugin instalado (allí no debe haber .env; crea tu carpeta de trabajo);
//   - la clave es una de las bloqueadas (claves personales que no se deben usar desde el plugin).
//     Solo se guarda su huella SHA-256, que no permite recuperar la clave.
import { createHash } from "node:crypto";
import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";

const BLOCKED_SHA256 = new Set([
  "707f7073e2475bd810877963e34b0fb4e68f6f51750c0716697e5435e0463de7", // clave personal de Bel: no se usa desde el plugin
]);

function fail(msg) {
  console.error(`\n✗ ${msg}\n`);
  process.exit(1);
}

export function apiKey(root) {
  if (existsSync(join(root, ".plugin-kit"))) {
    fail("Estás ejecutando las herramientas desde dentro del plugin. Crea tu carpeta de trabajo con\n  bash <plugin>/kit/tools/init_workspace.sh ~/Patxiscake-reels\ny trabaja allí.");
  }
  let key = (process.env.ELEVENLABS_API_KEY || "").trim();
  let from = "la variable ELEVENLABS_API_KEY";
  if (!key) {
    const env = join(root, ".env");
    if (existsSync(env)) {
      const m = readFileSync(env, "utf8").match(/^\s*ELEVENLABS_API_KEY\s*=\s*"?([^"\s]*)"?/m);
      if (m) key = m[1].trim();
      from = env;
    }
  }
  if (!key) {
    fail(
      "Falta TU clave de ElevenLabs. Cada persona usa la suya (sus créditos, su cuenta):\n" +
      "  1. elevenlabs.io → Developers → API keys → Create key\n" +
      "     Permisos: solo Text to Speech. Pon un límite de créditos.\n" +
      `  2. Pégala en ${join(root, ".env")} así:  ELEVENLABS_API_KEY=tu_clave\n` +
      "Nunca compartas ni pidas la clave de otra persona."
    );
  }
  const h = createHash("sha256").update(key).digest("hex");
  if (BLOCKED_SHA256.has(h)) {
    fail(`La clave de ${from} es una clave personal bloqueada en este plugin. Usa tu propia clave de ElevenLabs.`);
  }
  return key;
}
