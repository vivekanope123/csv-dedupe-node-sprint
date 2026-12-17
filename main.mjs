import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const inDir = process.env.MAKEFUN_INPUT_DIR || '/input';
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outDir, { recursive: true });

for (const name of readdirSync(inDir)) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync(join(inDir, name), 'utf8').split('\n');
  if (lines[lines.length - 1] === '') lines.pop(); // trailing empty line
  const seen = new Set();
  const kept = lines.length ? [lines[0]] : []; // header, once, unchanged
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i];
    if (!seen.has(row)) { seen.add(row); kept.push(row); }
  }
  const out = kept.length ? kept.join('\n') + '\n' : '';
  writeFileSync(join(outDir, name.slice(0, -3) + '.out'), out);
}
