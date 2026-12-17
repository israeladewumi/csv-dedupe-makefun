// One pass, one Set probe/row, kept runs copied whole.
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
