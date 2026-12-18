// One pass, one Set probe/data row, kept runs copied whole
// (~1.5x split+has/add, 5MB unique). Header once unchanged;
// only data rows deduped, first occurrence/order kept.
import * as fs from 'fs';
const name=fs.readdirSync('/input').find(f=>f.endsWith('.in'));
// latin1: byte-exact, CRLF kept in row.
const csv=fs.readFileSync('/input/'+name,'latin1'),
  seen=new Set(),kept=[];
// Past header: header-like row is data.
let pos=csv.indexOf('\n')+1||csv.length,run=0,end;
for(;pos<csv.length;pos=end+1){ // trailing '' ignored
  end=csv.indexOf('\n',pos);
  if(end<0)end=csv.length;
  const n=seen.size;
  seen.add(csv.slice(pos,end)); // whole line
  if(seen.size===n){ // dup: close kept run
    if(run<pos)kept.push(csv.slice(run,pos));
    run=end+1;
  }
}
run<csv.length&&kept.push(csv.slice(run));
let out=kept.join('');
if(out&&!out.endsWith('\n'))out+='\n';
fs.mkdirSync('/output',{recursive:true});
fs.writeFileSync('/output/'+name.slice(0,-3)+'.out',out,'latin1');
