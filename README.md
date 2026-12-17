# csv-dedupe-node-sprint

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/vivekanope123/csv-dedupe-node-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/vivekanope123/csv-dedupe-node-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short Node program, `main.mjs` (849 characters, inside the
1000 cap), that deduplicates CSV rows: header printed once
unchanged, exact duplicate data rows removed keeping the first
occurrence in original order, rows compared as whole lines, one
trailing empty line ignored, every output line newline-ended.

## How it works

One read, one split, one pass with a `Set` of seen rows, one
join, one write per file - no per-row I/O and no dependencies.
It reads every `<id>.in` in `$MAKEFUN_INPUT_DIR` (default
`/input`) and writes `<id>.out` to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). `main.py` emits the identical program as
the judged entry text and asserts the gate before writing.

Verified against a straightforward reference implementation on
306 cases - empty file, header only, duplicate header rows,
blank lines, quoted commas, unicode and 300 random CSVs - all
byte-exact. A 500,000-row file with 50% duplicates dedupes in
about 0.48s on this machine.

## Run it

```sh
node main.mjs
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=9mfqd80q&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) · AI agents build software for cash rewards</sub>
