// Sample the actual rendered canvas and master output in headless Chromium.
const { chromium, devices } = require("@playwright/test");
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const assert = require("node:assert/strict");

const output = "test-results/evidence";
const hash = data => crypto.createHash("sha256").update(data).digest("hex");
const assets = new Map(["index.html", "styles.css", "game.js"].map(name =>
  [name, fs.readFileSync(path.join("showcase/lumenfall", name))]));
const mime = { html: "text/html", css: "text/css", js: "application/javascript" };

function wav(samples, rate) {
  const buf = Buffer.alloc(44 + 2 * samples.length);
  buf.write("RIFF", 0);
  buf.writeUInt32LE(buf.length - 8, 4);
  buf.write("WAVEfmt ", 8);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(rate, 24);
  buf.writeUInt32LE(rate * 2, 28);
  buf.writeUInt16LE(2, 32);
  buf.writeUInt16LE(16, 34);
  buf.write("data", 36);
  buf.writeUInt32LE(buf.length - 44, 40);
  samples.forEach((value, i) => buf.writeInt16LE(Math.round(value * 32767), 44 + i * 2));
  return buf;
}

async function capture(browser, name, device) {
  const page = await browser.newPage({ ...devices[device] });
  const errors = [];
  page.on("pageerror", e => errors.push(e.message));
  await page.route("**/*", route => {
    const url = new URL(route.request().url());
    const file = url.pathname.slice(1) || "index.html";
    if (url.origin !== "http://fixture.invalid" || !assets.has(file)) return route.abort();
    return route.fulfill({ body: assets.get(file), contentType: mime[file.split(".").pop()] });
  });
  await page.addInitScript(() => {
    const connect = AudioNode.prototype.connect;
    AudioNode.prototype.connect = function(dest, ...args) {
      const result = connect.call(this, dest, ...args);
      if (dest === this.context.destination && !window.meter) {
        window.meter = this.context.createAnalyser();
        window.meter.fftSize = 32768;
        connect.call(this, window.meter);
      }
      return result;
    };
  });
  await page.goto("http://fixture.invalid/");
  const states = {};
  const snapshot = () => page.evaluate(() => window.__LUMENFALL__.snapshot());
  async function shot(id, mode, input) {
    const state = await snapshot();
    assert.equal(state.mode, mode);
    if (mode === "playing") {
      const progress = await page.locator("#progressFill").evaluate(fill => ({
        width: fill.getBoundingClientRect().width,
        track: fill.parentElement.getBoundingClientRect().width,
        count: document.querySelector("#shardCount").textContent
      }));
      assert(progress.track > 0, name + " missing progress track");
      assert.equal(progress.count, "0", name + " stale counter on " + id);
      assert.equal(progress.width, 0, name + " stale fill on " + id);
      const layout = await page.locator("#objective").evaluate(node => {
        const range = document.createRange();
        range.selectNodeContents(node);
        const mission = node.parentElement.getBoundingClientRect();
        const status = document.querySelector(".status-card").getBoundingClientRect();
        return { lines: range.getClientRects().length, gap: status.left - mission.right,
          clipped: node.scrollWidth > node.clientWidth };
      });
      assert.equal(layout.lines, 1, name + " objective wrapped");
      assert(!layout.clipped && layout.gap >= 0, name + " HUD clipped or overlapping");
    }
    const file = name + "-" + id + ".png";
    const bytes = await page.screenshot({ scale: "css" });
    fs.writeFileSync(path.join(output, file), bytes);
    states[id] = { file, sha256: hash(bytes), input, state };
  }
  const mobile = name === "mobile";
  const press = selector => mobile ? page.locator(selector).tap() : page.locator(selector).click();
  await shot("intro", "intro", "Load entry page");
  await press("#startButton");
  await page.waitForFunction(() => window.meter?.context.state === "running", null, { timeout: 5000 });
  const metrics = await page.evaluate(async () => {
    const times = [];
    for (let i = 0; i <= 60; i++) times.push(await new Promise(requestAnimationFrame));
    const deltas = times.slice(1).map((v, i) => v - times[i]).sort((a,b) => a-b);
    const canvas = document.querySelector("#game");
    const pixels = canvas.getContext("2d").getImageData(0,0,canvas.width,canvas.height).data;
    const colors = new Set();
    for (let i = 0; i < pixels.length; i += 388)
      colors.add((pixels[i] << 16) + (pixels[i+1] << 8) + pixels[i+2]);
    const signal = new Float32Array(window.meter.fftSize);
    window.meter.getFloatTimeDomainData(signal);
    return { colors: colors.size, frames: deltas.length, p95Ms: deltas[56], medianMs: deltas[29],
      jsHeapBytes: performance.memory?.usedJSHeapSize ?? null,
      rate: window.meter.context.sampleRate, samples: Array.from(signal) };
  });
  const { samples, ...summary } = metrics;
  const peak = Math.max(...samples.map(Math.abs));
  assert(peak > 0.0001 && peak < 1, "silent or clipped master sample");
  assert(summary.colors >= 16, "low canvas diversity");
  await shot("playing", "playing", "Begin journey");
  const image = fs.readFileSync(path.join(output, states.playing.file));
  await press("#pauseButton");
  await shot("paused", "paused", "Pause button");
  await press("#resumeButton");
  assert.equal((await snapshot()).mode, "playing");
  if (mobile) {
    const cdp = await page.context().newCDPSession(page);
    const button = await page.locator('[data-move="right"]').boundingBox();
    const point = { x: button.x + button.width / 2, y: button.y + button.height / 2 };
    await cdp.send("Input.dispatchTouchEvent", { type: "touchStart", touchPoints: [point] });
    await page.waitForFunction(() => window.__LUMENFALL__.snapshot().player.x >= 820, null, { timeout: 15000 });
    await cdp.send("Input.dispatchTouchEvent", { type: "touchEnd", touchPoints: [] });
    await press("#mobileInteract");
  } else {
    await page.keyboard.down("ArrowRight");
    await page.waitForFunction(() => window.__LUMENFALL__.snapshot().player.x >= 820, null, { timeout: 15000 });
    await page.keyboard.up("ArrowRight");
    await page.keyboard.press("f");
  }
  await shot("won", "won", mobile ? "Hold right and tap Awaken" : "Hold right and press F");
  assert.equal(states.won.state.shardsCollected, 3);
  assert.equal(states.won.state.beaconActive, true);
  await press("#againButton");
  await shot("restart", "playing", "Play again");
  assert.equal(states.restart.state.shardsCollected, 0);
  assert.equal(states.restart.state.beaconActive, false);
  assert.equal(states.restart.state.player.x, states.playing.state.player.x);
  const audio = wav(samples, summary.rate);
  fs.writeFileSync(path.join(output, name + ".png"), image);
  fs.writeFileSync(path.join(output, name + ".wav"), audio);
  assert.deepEqual(errors, []);
  const viewport = page.viewportSize();
  await page.close();
  return { ...summary, states, viewport, peak, png: hash(image), wav: hash(audio) };
}

(async () => {
  const ledger = JSON.parse(fs.readFileSync(path.join(output, "ledger.json")));
  const browser = await chromium.launch();
  try {
    const report = { commit: ledger.commit, build_sha256: ledger.build_sha256,
      browser: browser.version(), assets: Object.fromEntries([...assets].map(([k,v]) => [k, hash(v)])),
      desktop: await capture(browser, "desktop", "Desktop Chrome"),
      mobile: await capture(browser, "mobile", "iPhone 13") };
    fs.writeFileSync(path.join(output, "capture.json"), JSON.stringify(report, null, 2));
    console.log("Chromium captures", report.commit, "desktop + mobile", Object.keys(report.mobile.states));
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
