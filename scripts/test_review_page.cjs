// Exercise export in temporary storage. Never submit or retain a synthetic assessment.
const { chromium } = require("@playwright/test");
const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const fs = require("node:fs/promises");

(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({viewport:{width:390,height:844}});
    const errors = [];
    page.on("pageerror", err => errors.push(err.message));
    await page.goto(pathToFileURL("test-results/evidence/review.html").href);
    assert.equal(await page.locator("article img").count(), 10);
    assert.equal(await page.locator("audio").count(), 2);
    await page.evaluate(() => Promise.all([...document.querySelectorAll("article img")].map(i => i.decode())));
    await page.locator("article img").first().click();
    await page.locator("dialog img").click();
    assert.equal(await page.locator("dialog").isVisible(), false);
    assert.equal(await page.evaluate(() => document.querySelector("form").checkValidity()), false);
    await page.fill("[name=reviewer]", "fixture");
    for (const el of await page.locator("select").all()) await el.selectOption("unassessed");
    for (const el of await page.locator("textarea").all()) await el.fill("界面自动测试");
    const download = page.waitForEvent("download");
    await page.locator("button").click();
    const file = await download;
    const packet = JSON.parse(await fs.readFile(await file.path(), "utf8"));
    assert.equal(Object.keys(packet.items).length, 12);
    assert(Object.values(packet.items).every(x => x.result === "unassessed"));
    assert.deepEqual(errors, []);
    if (process.argv[2]) await file.saveAs(process.argv[2]);
    await file.delete();
    console.log("Offline form verified: 10 images, 2 audio controls, 12 unresolved test findings");
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
