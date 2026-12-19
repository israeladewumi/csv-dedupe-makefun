// One pass, one Set probe/data row; kept runs
// concatenated whole, never rebuilt row by row
// (~1.15x array-join, alternating-dup 5MB).
// Header once; data rows only, first/order kept.
import*as fs from'fs';
const name=fs.readdirSync('/input').find(f=>f.endsWith('.in'));
const csv=fs.readFileSync('/input/'+name,'latin1'), // byte-exact
  seen=new Set(),L=csv.length;
let pos=csv.indexOf('\n')+1||L,run=0,end,out='';
// Past header (header-like row is data); trailing
// empty line never visited.
for(;pos<L;pos=end+1){
  end=csv.indexOf('\n',pos);
  if(end<0)end=L;
  // add+size: unchanged size = duplicate.
  if(seen.size===seen.add(csv.slice(pos,end)).size){
    if(run<pos)out+=csv.slice(run,pos); // close run
    run=end+1;
  }
}
run<L&&(out+=csv.slice(run)+(csv[L-1]==='\n'?'':'\n')); // final \n
fs.mkdirSync('/output',{recursive:true});
fs.writeFileSync('/output/'+name.slice(0,-3)+'.out',out,'latin1');
