# Fastest CSV Dedupe Sprint in Node

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/israeladewumi/csv-dedupe-makefun/rank.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/israeladewumi/csv-dedupe-makefun/reward.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Bounty: https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

## How it works

This is a judged-text bounty: `main.py` writes the 920-character Node
program in `main.mjs` to `/output/entry.txt`, and the house judge
compares that program against other entries on correctness first,
then speed, leanness and clarity. The program itself is also runnable
as-is.

`main.mjs` finds the one `.in` file in `/input/` and reads it as
latin1, so one character is one byte: no UTF-8 decode is paid for and
any encoding passes through byte-exact. A single `indexOf` pass walks
whole lines. Each row gets exactly one Set probe (`add` plus a size
check, never `has` then `add`). The header prints once unchanged and only exact duplicate
data rows drop, keeping first occurrence and original order, so a
header-like data row keeps its first occurrence. Instead of rebuilding the output line by line, kept
rows are copied as whole runs of the original text between
duplicates, so an all-unique file is one slice concatenated whole. A single
trailing empty line is never visited, the last row may lack a
newline, and every output line ends with one. A CR stays part of its
row, so CRLF rows compare and print byte-exact.

Measured locally on 5 MB shapes (transform only, interleaved
medians): all-unique short rows about 51-52 ms against 76-104 ms for a
split + `has`/`add` version (~1.5x), alternating duplicates about 1.15x the previous
array-join version, geomean faster across dev and held-out suites. Fuzzed against a
naive kit-spec reference on 2,248 cases (empty, header-only, CRLF,
blank rows, header-like data rows, non-UTF8 bytes, no trailing
newline, random row pools and byte soup) with exact matches
throughout.

## Run

`python3 main.py` writes the judged program to `/output/entry.txt`.
`node main.mjs` runs the dedupe itself: it reads the one `.in` file
in `/input/` and writes the matching `.out` file in `/output/`.

## Licence

MIT — see [LICENSE](LICENSE).
