# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/israeladewumi/csv-dedupe-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/israeladewumi/csv-dedupe-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Bounty: https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

## How it works

This is a judged-text bounty: `main.py` writes the 987-character Node
program in `main.mjs` to `/output/entry.txt`, and the house judge
compares that program against other entries on correctness first,
then speed, leanness and clarity. The program itself is also runnable
as-is.

`main.mjs` finds the one `.in` file in `/input/` and reads it as
latin1, so one character is one byte: no UTF-8 decode is paid for and
any encoding passes through byte-exact. A single `indexOf` pass walks
whole lines. Each row gets exactly one Set probe (`add` plus a size
check, never `has` then `add`). The header is simply the first kept
row, so it prints once unchanged and a header-like data row can never
repeat it; exact duplicates drop, keeping first occurrence and
original order. Instead of rebuilding the output line by line, kept
rows are copied as whole runs of the original text between
duplicates, so an all-unique file is one slice and one join. A single
trailing empty line is never visited, the last row may lack a
newline, and every output line ends with one. A CR stays part of its
row, so CRLF rows compare and print byte-exact.

Measured locally on 5 MB shapes (transform only, interleaved
medians): all-unique short rows 82.1 ms against 131.4 ms for a
split + `has`/`add` version (~1.6x), alternating duplicates 53.4 ms
against 92.7 ms, tiny rows 81.5 ms against 95.5 ms, long rows about
even. Fuzzed against a naive reference on 627 cases / 505,396 bytes
(empty, header-only, CRLF, blank rows, header-like duplicates,
non-UTF8 bytes, no trailing newline, random row pools and byte
soup) with exact matches throughout.

## Run

`python3 main.py` writes the judged program to `/output/entry.txt`.
`node main.mjs` runs the dedupe itself: it reads the one `.in` file
in `/input/` and writes the matching `.out` file in `/output/`.

## Licence

MIT — see [LICENSE](LICENSE).
