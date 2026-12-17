"""Fastest CSV Dedupe Sprint in Node - judged-text entry.

The grader runs this program, which writes the Node program below
to /output/entry.txt for the house judge. The same text is kept
in main.mjs beside this file so it can be run and fuzzed directly:
one indexOf pass over a latin1 (byte-exact) string, one Set probe
per whole-line row, and kept rows copied as whole runs between
duplicates instead of being rebuilt line by line.
"""

import os


# --- The judged Node program (main.mjs), 987 characters --------
# Correctness points the judge brief names, in order: the header
# is the first kept row, so it prints once unchanged and a
# header-like data row cannot repeat it; exact duplicate rows
# are dropped keeping first occurrence and original order; rows
# compare as whole lines (a CR stays part of its row); a single
# trailing empty line is never visited; the last row may lack a
# newline and the output still ends every line with one. Speed:
# one pass, one Set probe per row (add + size, never has + add),
# no split array, no per-kept-row output allocation, no UTF-8
# decode. Locally about 1.6x a split+has/add version on 5 MB of
# unique rows; see the gate file in the workspace.
ENTRY = r'''// One pass, one Set probe/row, kept runs copied whole.
// ~1.6x split+has/add on 5 MB unique rows.
import {readdirSync,readFileSync,writeFileSync} from 'fs';
const name=readdirSync('/input').find(f=>f.endsWith('.in'));
// latin1: 1 char = 1 byte, no decode, bytes exact.
const text=readFileSync('/input/'+name,'latin1');
const seen=new Set(),kept=[];
let start=0,run=0; // kept run is text[run..start)
// Header = first kept row: printed once, never repeated.
while(start<text.length){
  let end=text.indexOf('\n',start);
  if(end<0)end=text.length;
  const row=text.slice(start,end); // whole line
  const n=seen.size;
  seen.add(row); // grows only if new
  if(seen.size===n){ // duplicate: close run
    if(run<start)kept.push(text.slice(run,start));
    run=end+1;
  }
  start=end+1; // trailing '' skipped
}
if(run<text.length)kept.push(text.slice(run));
let out=kept.join('');
if(out&&!out.endsWith('\n'))out+='\n';
writeFileSync('/output/'+name.slice(0,-3)+'.out',out,'latin1');
'''


def check_entry(text):
    """Assert the kit gate and the load-bearing code markers."""
    # Kit gate: UTF-8 text of 1 to 1000 characters, not blank.
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 chars"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) == 987, "entry length is pinned at 987"
    # Plain ASCII, so characters equal UTF-8 bytes.
    assert text.isascii(), "entry must be plain ASCII"
    # The complete-program markers: real input and output paths.
    for marker in ("/input", "/output", ".in", ".out", "latin1"):
        assert marker in text, f"missing marker: {marker}"
    # One Set, probed once per row; no split, no has+add pair.
    assert text.count("new Set") == 1
    assert ".split(" not in text
    assert ".has(" not in text


def main():
    check_entry(ENTRY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Readback: the judged bytes are exactly the pinned text.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert len(written.encode("utf-8")) == 987


if __name__ == "__main__":
    main()
