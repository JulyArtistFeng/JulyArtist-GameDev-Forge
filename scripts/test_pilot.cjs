// Replay frozen anonymous submissions, including negative results. Never patch a submission.
const fs=require("node:fs"),assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url"),{createHash}=require("node:crypto");
const {chromium}=require("@playwright/test");
const dir="evals/tideway-pilot/",out="test-results/tideway-pilot/";
const sha=x=>createHash("sha256").update(x).digest("hex");
function assemble(r){
 const src=fs.readFileSync(dir+"base.html","utf8").match(/[^\n]*\n|[^\n]+$/g);
 for(const [start,end,lines] of [...r.patch].reverse())src.splice(start,end-start,...lines);
 const data=src.join("");assert.equal(sha(data),r.sha256);return data;
}
async function exercise(browser,id,file){
 const p=await browser.newPage({viewport:{width:320,height:770}});
 p.setDefaultTimeout(3000);
 const errors=[];p.on("pageerror",e=>errors.push(e.message));
 try{
  await p.goto(pathToFileURL(file).href);
  const results=await p.evaluate(()=>{
   const results={},q=s=>document.querySelector(s),redo=q("#redo");
   const stages=JSON.parse(q("#brief").textContent).stages;
   const count=()=>document.querySelectorAll(".cell.on").length;
   const key=(key,extra={})=>window.dispatchEvent(new KeyboardEvent("keydown",{key,bubbles:true,cancelable:true,...extra}));
   const step=(a,b)=>key(b-a===1?"ArrowRight":b-a===-1?"ArrowLeft":b>a?"ArrowDown":"ArrowUp");
   const go=v=>{
    const el=q('[data-v="'+v+'"]');
    // Trigger the same cell activation as a keyboard click.
    el.click();
   };
   const first=stages[0].path;
   results.initial=redo.disabled&&redo.textContent.trim()==="重做"&&redo.getAttribute("aria-keyshortcuts")==="Y";
   results.narrow=document.documentElement.scrollWidth<=innerWidth&&redo.getBoundingClientRect().width>=40;
   for(let i=1;i<4;i++)step(first[i-1],first[i]);
   q("#undo").click();key("Backspace");
   results.undo=count()===2&&!redo.disabled;
   for(const k of ["altKey","metaKey","ctrlKey","shiftKey"])key("y",{[k]:true});
   results.modifiers=count()===2;
   q("#hint").click();go(first.at(-1));
   redo.click();key("Y");
   results.redo=count()===4&&redo.disabled;
   key("Backspace");key("y");results.lowercase=count()===4;
   key("Backspace");q("#reset").click();
   results.reset=count()===1&&redo.disabled;
   step(first[0],first[1]);key("Backspace");
   const n=stages[0].size;
   const alternate=first.slice(2,-1).find(v=>Math.abs(v%n-first[0]%n)+Math.abs(Math.floor(v/n)-Math.floor(first[0]/n))===1);
   if(alternate!==undefined){step(first[0],alternate);results.branch=count()===2&&redo.disabled;}
   q("#reset").click();step(first[0],first[1]);key("Backspace");
   document.querySelectorAll("nav button")[1].click();results.switch=count()===1&&redo.disabled;
   q("nav button").click();
   step(first[0],first[1]);step(first[1],first[2]);key("Backspace");
   return results;
  });
  await p.reload();
  results.reload=await p.evaluate(()=>document.querySelector("#redo").disabled&&document.querySelectorAll(".cell.on").length===2);
  await p.click("#reset");
  const path=JSON.parse(await p.textContent("#brief")).stages[0].path;
  for(const v of [path[1],path[2],path[1]])await p.click('[data-v="'+v+'"]');
  results.backtrack=await p.locator("#redo").isEnabled()&&await p.locator(".cell.on").count()===2;
  await p.screenshot({path:out+id+".png",fullPage:true});
  await p.click("#reset");
  const more=await p.evaluate(()=>{
   const q=s=>document.querySelector(s),steps=JSON.parse(q("#brief").textContent).stages;
   const key=key=>window.dispatchEvent(new KeyboardEvent("keydown",{key,cancelable:true,bubbles:true}));
   let stages=0,locked=true;
   for(const {path} of steps){
    for(let i=1;i<path.length;i++){
     const d=path[i]-path[i-1];key(d===1?"ArrowRight":d===-1?"ArrowLeft":d>0?"ArrowDown":"ArrowUp");
    }
    if(q("#next").hidden)break;
    key("Backspace");key("y");
    locked=locked&&!q("#next").hidden&&q("#redo").disabled&&document.querySelectorAll(".cell.on").length===path.length;
    stages++;q("#next").click();
   }
   return {locked,journey:stages===8&&!q("nav .done")};
  });
  return {...results,...more,clean:!errors.length};
 }finally{await p.close()}
}
(async()=>{
 fs.mkdirSync(out,{recursive:true});
 const browser=await chromium.launch(), report={browser:browser.version(),results:{}};
 try{
  for(const [id,r] of Object.entries(JSON.parse(fs.readFileSync(dir+"runs.json")))){
   assert.match(id,/^[A-F]$/);
   const file=out+id+".html";fs.writeFileSync(file,assemble(r));
   try{report.results[id]=await exercise(browser,id,file)}
   catch(e){report.results[id]={error:e.message.slice(0,240)}}
   console.log("Pilot",id,JSON.stringify(report.results[id]));
  }
  report.product=await exercise(browser,"integrated","test-results/tideway/index.html");
  console.log("Integrated",JSON.stringify(report.product));
  fs.writeFileSync(out+"result.json",JSON.stringify(report,null,2));
  assert(Object.values(report.product).every(Boolean),"integrated control regression");
  assert.equal(Object.keys(report.results).length,6);
  assert(Object.values(report.results).every(row=>!row.error));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
