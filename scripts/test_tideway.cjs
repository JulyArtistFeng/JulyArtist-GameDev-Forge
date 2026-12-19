// Exercise compiler output via public controls. No writes to the game's state.
const { chromium, devices } = require("@playwright/test");
const { execFileSync } = require("node:child_process");
const { pathToFileURL } = require("node:url");
const fs = require("node:fs");
const { createHash } = require("node:crypto");
const assert = require("node:assert/strict");
const root = "test-results/tideway";
const sha = data => createHash("sha256").update(data).digest("hex");

async function play(browser, name, mobile) {
  const page = await browser.newPage({ ...devices[mobile ? "iPhone 13" : "Desktop Chrome"] });
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  page.on("request", r => { if (!r.url().startsWith("file:")) errors.push(r.url()); });
  page.setDefaultTimeout(5000);
  await page.goto(pathToFileURL(root+"/index.html").href);
  const stages = JSON.parse(await page.locator("#brief").textContent()).stages;
  const hit = sel => mobile ? page.tap(sel) : page.click(sel);
  const cell = v => '[data-v="'+v+'"]';
  const count = async n => assert.equal(await page.locator(".cell.on").count(), n);
  const shot = async id => {
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await page.screenshot({path:root+"/"+name+"-"+id+".png",fullPage:true,scale:"css"});
  };
  await count(1);
  await shot("open");
  await hit("#audio");
  assert.equal(await page.getAttribute("#audio","aria-pressed"), "true");
  await hit("#hint");
  assert.equal(await page.getAttribute(".hint","data-v"),String(stages[0].path[1]));
  await hit(cell(stages[0].path.at(-1)));
  await count(1);
  await hit(cell(stages[0].path[1]));
  await count(2);
  await page.reload();
  await count(2);
  await hit("#undo");
  await count(1);
  if (!mobile) {
    const coords = async v => {
      const box = await page.locator(cell(v)).boundingBox();
      return [box.x+box.width/2,box.y+box.height/2];
    };
    await page.mouse.move(...await coords(stages[0].path[0]));
    await page.mouse.down();
    await page.mouse.move(...await coords(stages[0].path[1]),{steps:8});
    await page.mouse.up();
    await count(2);
    await hit("#reset");
  }
  for (const [index,stage] of stages.entries()) {
    await count(1);
    for (let j=1;j<stage.path.length;j++) {
      const d=stage.path[j]-stage.path[j-1];
      if (mobile) await hit(cell(stage.path[j]));
      else await page.keyboard.press(d===1?"ArrowRight":d===-1?"ArrowLeft":d>0?"ArrowDown":"ArrowUp");
      await count(j+1);
      if(index===stages.length-1 && j===12) await shot("mid");
    }
    assert(await page.isVisible("#next"));
    assert.equal(await page.locator("nav .done").count(),index+1);
    if (index===stages.length-1) await shot("complete");
    await hit("#next");
  }
  await count(1);
  assert.equal(await page.locator("nav .done").count(),0);
  assert.deepEqual(errors,[]);
  await page.close();
  return stages.length;
}

(async()=>{
  const started=Date.now();
  execFileSync("python",["scripts/build_tideway.py",root],{stdio:"inherit"});
  const build=JSON.parse(fs.readFileSync(root+"/build.json"));
  assert.equal(build.html_sha256,sha(fs.readFileSync(root+"/index.html")));
  const browser=await chromium.launch();
  try {
    const result={...build,browser:browser.version(),commit:process.env.GITHUB_SHA || null};
    for(const name of ["desktop","mobile"]) result[name]=await play(browser,name,name==="mobile");
    result.elapsed_ms=Date.now()-started;
    fs.writeFileSync(root+"/journey.json",JSON.stringify(result,null,2));
    console.log("Tideway journey PASS", JSON.stringify(result));
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
