// Independent oracle: enumerate simple paths once, grouping by visited set.
const assert=require("node:assert/strict");
const source=require("node:fs").readFileSync("studio/editor.html","utf8");
const routes=new Function(source.slice(source.indexOf("function routes"),source.indexOf("function validate"))+"; return routes")();
const oracle=new Map();
function walk(x,y,path){
 if(x<0||x>3||y<0||y>3||path.includes(4*y+x))return;
 path=[...path,4*y+x];
 if(x===3&&y===3){
  const mask=path.reduce((a,v)=>a+2**v,0);
  if(!oracle.has(mask))oracle.set(mask,[]);
  oracle.get(mask).push(path);return
 }
 walk(x+1,y,path);walk(x-1,y,path);walk(x,y+1,path);walk(x,y-1,path);
}
walk(0,0,[]);
let count=0;
for(let mask=0;mask<=65535;mask++){
 const expected=oracle.get(mask)||[],actual=routes(mask);
 assert.equal(actual.length,Math.min(2,expected.length));
 if(actual.length===1){count++;assert.deepEqual(actual,expected)}
}
assert.equal(count,116);
for(const v of [null,34959.2,"34959",-1,65536+34959])assert.deepEqual(routes(v),[]);
console.log("Verified 65536 masks, 116 unique boards");
