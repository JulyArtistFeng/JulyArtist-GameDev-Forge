require("./check_boards.cjs");
const {chromium}=require("@playwright/test");
const fs=require("node:fs");
const {pathToFileURL}=require("node:url");
const assert=require("node:assert/strict");
const out="test-results/studio";
fs.mkdirSync(out,{recursive:true});
require("node:child_process").execFileSync("python",["scripts/build_studio.py",out+"/studio.html"],{stdio:"inherit"});
(async()=>{
 const browser=await chromium.launch();
 try{
  const p=await browser.newPage({viewport:{width:1360,height:940}});
  const errors=[];p.on("pageerror",e=>{errors.push(e.message);console.error(e.message)});p.setDefaultTimeout(6000);
  await p.goto(pathToFileURL(out+"/studio.html").href);
  const frame=p.frameLocator("#frame");
  async function command(value){await p.fill("#command",value);await p.press("#command","Enter")}
  async function save(id,name){
   const wait=p.waitForEvent("download");await p.click("#"+id);
   await (await wait).saveAs(out+"/"+name);
  }
  await frame.locator("nav button").first().waitFor();
  await command("改名为星港，4关，地图3");
  await frame.getByText("星港",{exact:true}).waitFor();
  assert.equal(await frame.locator("nav button").count(),4);
  await command("地图1，99关");
  assert.equal(await p.inputValue("#field-map"),"3");
  await p.click("#undo");assert.equal(await p.inputValue("#field-levels"),"8");
  await p.click("#redo");assert.equal(await p.inputValue("#field-levels"),"4");
  await p.click("#design");
  await p.click("#tile1");
  assert(await p.isDisabled("#commitMap"));
  await p.click("#repair");
  assert.match(await p.textContent("#verdict"),/改动 1 格/);
  await p.click("#generate");
  await p.click("#commitMap");
  await frame.getByText(/自定航线/).first().waitFor();
  await save("save","project.json");
  const custom=JSON.parse(fs.readFileSync(out+"/project.json","utf8")).settings.board;
  assert(custom && custom!==34959);
  await p.click("#design");await p.click("#clearMap");
  await p.click("#undo");
  await save("export","puzzle.html");
  await p.setInputFiles("#load",{name:"bad.json",mimeType:"application/json",
    buffer:Buffer.from(JSON.stringify({format:"forge-studio/1",settings:{kind:"puzzle",title:"<script>",levels:3,map:2}}))});
  await p.waitForSelector("#status.bad");
  assert.equal(await p.inputValue("#field-title"),"星港");
  await p.selectOption("#kind","action");
  await command("生命5，速度120，冲刺冷却1，脉冲冷却2秒");
  await frame.locator("#startButton").click();
  await frame.locator("#healthRow span").nth(4).waitFor();
  await p.screenshot({path:out+"/studio.png",fullPage:true});
  await save("export","action.html");
  await p.setInputFiles("#load",out+"/project.json");
  await frame.getByText("星港",{exact:true}).waitFor();
  await frame.getByText(/自定航线/).first().waitFor();
  await p.setViewportSize({width:390,height:844});
  assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await p.goto(pathToFileURL(out+"/puzzle.html").href);
  const levels=JSON.parse(await p.locator("#brief").textContent()).stages;
  assert.equal(levels.length,4);
  assert.equal(levels[0].path.reduce((mask,v)=>mask|(1<<v),0),custom);
  for(const level of levels){
   for(const v of level.path.slice(1))await p.click('[data-v="'+v+'"]');
   await p.click("#next");
  }
  await p.setViewportSize({width:1280,height:800});
  await p.goto(pathToFileURL(out+"/action.html").href);
  await p.click("#startButton");
  assert.equal(await p.evaluate(()=>window.__LUMENFALL__.snapshot().player.hearts),5);
  await p.keyboard.down("ArrowRight");
  await p.waitForFunction(()=>window.__LUMENFALL__.snapshot().player.x>=825);
  await p.keyboard.up("ArrowRight");await p.keyboard.press("f");
  assert.equal(await p.evaluate(()=>window.__LUMENFALL__.snapshot().mode),"won");
  assert.deepEqual(errors,[]);
  console.log("Studio PASS: edit, reject, undo, redo, reload, 4 puzzles and action victory");
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
