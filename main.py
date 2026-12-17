import os
from pathlib import Path

ENTRY = """import{createReadStream,readdirSync,writeFileSync}from'node:fs';
import{createInterface}from'node:readline';
const id=readdirSync('/input').find(n=>n.endsWith('.in')).slice(0,-3);
const seen=new Set(),kept=[];let header=true;
// Streamed, not loaded whole: duplicates drop on arrival; unique rows only.
// crlfDelay:Infinity folds CRLF to \\n output.
const rl=createInterface({input:createReadStream(`/input/${id}.in`,'utf8'),crlfDelay:Infinity});
for await(const line of rl){
 if(header){kept.push(line);header=false;continue;} // as-is, outside Set,
 const size=seen.size;seen.add(line); // one probe; growth = first sighting
 if(seen.size>size)kept.push(line); // equal-to-header row kept once
}
// Final \\n: no phantom row (one trailing empty line ignored); \\n\\n: one
// real empty row, deduped. Empty file -> empty output.
writeFileSync(`/output/${id}.out`,kept.length?kept.join('\\n')+'\\n':'');
"""

output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
