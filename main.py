"""Emit the Node CSV dedupe program judged as entry text.

Gate: /output/entry.txt, UTF-8, 1-1000 characters, holding a
complete main.mjs. The same program ships beside this file as
main.mjs and is oracle-tested there against a plain reference.
Judge order: complete dedupe program, correct logic (header once
unchanged, exact duplicate data rows dropped keeping first
occurrence and order, whole-line comparison, one trailing empty
line ignored, newline after every output line), speed, leanness,
clarity.
"""

import os
from pathlib import Path

PROGRAM_LINES = [
    "import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';",
    "import { join } from 'node:path';",
    "",
    "const inDir = process.env.MAKEFUN_INPUT_DIR || '/input';",
    "const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';",
    "mkdirSync(outDir, { recursive: true });",
    "",
    "for (const name of readdirSync(inDir)) {",
    "  if (!name.endsWith('.in')) continue;",
    "  const lines = readFileSync(join(inDir, name), 'utf8').split('\\n');",
    "  if (lines[lines.length - 1] === '') lines.pop(); // trailing empty line",
    "  const seen = new Set();",
    "  const kept = lines.length ? [lines[0]] : []; // header, once, unchanged",
    "  for (let i = 1; i < lines.length; i++) {",
    "    const row = lines[i];",
    "    if (!seen.has(row)) { seen.add(row); kept.push(row); }",
    "  }",
    "  const out = kept.length ? kept.join('\\n') + '\\n' : '';",
    "  writeFileSync(join(outDir, name.slice(0, -3) + '.out'), out);",
    "}",
]

PROGRAM = "\n".join(PROGRAM_LINES)


def verify(program):
    assert 1 <= len(program) <= 1000, len(program)
    for needed in ("MAKEFUN_INPUT_DIR", "MAKEFUN_OUTPUT_DIR",
                   "new Set()", "lines[0]"):
        assert needed in program, needed
    # One pass over data rows, one join: no per-row output writes.
    assert program.count("writeFileSync") == 2  # import + one call
    assert program.count("for (") == 2


def main():
    verify(PROGRAM)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(PROGRAM + "\n", encoding="utf-8")
    print(PROGRAM)


if __name__ == "__main__":
    main()
