# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/berkahmuse/csvdedupe0711-berkahmuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/berkahmuse/csvdedupe0711-berkahmuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Bounty: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

Entry for the make.fun competition
`u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`
by @berkahmuse.

`main.py` writes `/output/entry.txt`: a short Node program (`main.mjs`) that
reads the CSV in `/input/<id>.in` and writes the deduplicated CSV to
`/output/<id>.out` — header once, exact duplicate data rows removed keeping
the first occurrence in original order, every output line ending in `\n`.

How it works, and why it stays lean on large inputs:

- **Streaming, not load-and-split.** Rows arrive one at a time through
  `createReadStream` + `readline`, so the whole file (and every duplicate
  row in it) is never held in memory. Memory tracks only the unique rows
  that must be written out anyway; duplicates are dropped on arrival.
- **One Set probe per row.** Whole lines are compared exactly. Instead of
  `has()` then `add()` (two hash lookups), the program adds the row and
  checks whether the set grew — growth means first occurrence, so the row
  is kept, in order.
- **Header outside the set.** The first line is kept as-is and never entered
  into the dedupe set, so a data row identical to the header is still kept
  exactly once.
- **Trailing lines fall out of `readline` naturally.** A final `\n` yields
  no phantom row, so a single trailing empty line is ignored; a file ending
  in `\n\n` yields one real empty data row, deduped like any other (empty
  rows in the middle likewise keep only their first occurrence). An empty
  file writes an empty output; a header-only file writes the header plus
  `\n`.
- **CRLF folded.** `crlfDelay: Infinity` treats `\r\n` as one line break
  even when split across stream chunks, so CRLF and LF copies of a row
  dedupe together and output lines always end with a plain `\n`.

Verified against duplicate rows, a data row equal to the header, trailing
`\n`, trailing `\n\n`, no trailing newline, repeated empty rows in the
middle, header-only, empty, and CRLF inputs.

Run it with:

```sh
python3 main.py   # writes /output/entry.txt (the Node program)
node main.mjs     # the entry itself, against /input/<id>.in
```
