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
  await page.getByRole("button", { name: "BEGIN THE JOURNEY" }).click();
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
  const image = await page.screenshot();
  const audio = wav(samples, summary.rate);
  fs.writeFileSync(path.join(output, name + ".png"), image);
  fs.writeFileSync(path.join(output, name + ".wav"), audio);
  assert.deepEqual(errors, []);
  const viewport = page.viewportSize();
  await page.close();
  return { ...summary, viewport, peak, png: hash(image), wav: hash(audio) };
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
    console.log("Chromium captures", JSON.stringify(report));
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
