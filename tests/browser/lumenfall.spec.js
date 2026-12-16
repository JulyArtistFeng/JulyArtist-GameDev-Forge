const { test, expect } = require("@playwright/test");

async function snapshot(page) {
  return page.evaluate(() => window.__LUMENFALL__.snapshot());
}

async function walkRightUntil(page, targetX) {
  for (let attempt = 0; attempt < 180; attempt += 1) {
    const state = await snapshot(page);
    if (state.player.x >= targetX - 18) return state;
    await page.keyboard.down("ArrowRight");
    await page.waitForTimeout(45);
    await page.keyboard.up("ArrowRight");
  }
  throw new Error("Player did not reach the expected route marker: " + targetX);
}

test("desktop player can complete the echo-to-beacon journey", async ({ page, isMobile }) => {
  test.skip(isMobile, "Keyboard route is covered by the desktop Chromium project.");
  const externalRequests = [];
  const pageErrors = [];
  page.on("request", (request) => {
    const url = new URL(request.url());
    if (url.origin !== "http://127.0.0.1:4173") externalRequests.push(request.url());
  });
  page.on("pageerror", (error) => pageErrors.push(error.message));

  await page.goto("/");
  await expect(page).toHaveTitle(/LUMENFALL/);
  await expect(page.getByRole("heading", { name: "LUMENFALL" })).toBeVisible();
  await page.getByRole("button", { name: "BEGIN THE JOURNEY" }).click();
  await expect(page.locator("#hud")).toBeVisible();

  const initial = await snapshot(page);
  expect(initial.mode).toBe("playing");
  expect(initial.player.x).toBe(140);

  await walkRightUntil(page, 300);
  await walkRightUntil(page, 500);
  await walkRightUntil(page, 700);
  const afterEchoes = await snapshot(page);
  expect(afterEchoes.shardsCollected).toBe(3);
  await expect(page.locator("#shardCount")).toHaveText("3");

  await walkRightUntil(page, 835);
  await page.keyboard.press("f");
  await expect(page.locator("#outcome")).toBeVisible();
  await expect(page.locator("#outcomeTitle")).toContainText("RETURNS");
  const ending = await snapshot(page);
  expect(ending.mode).toBe("won");
  expect(ending.beaconActive).toBe(true);
  expect(ending.shardsCollected).toBe(3);

  expect(externalRequests).toEqual([]);
  expect(pageErrors).toEqual([]);
});

test("desktop pause and resume preserve the active journey", async ({ page, isMobile }) => {
  test.skip(isMobile, "Desktop keyboard pause route is covered by desktop Chromium.");
  await page.goto("/");
  await page.getByRole("button", { name: "BEGIN THE JOURNEY" }).click();
  await page.keyboard.press("Escape");
  await expect(page.locator("#pauseScreen")).toBeVisible();
  await page.getByRole("button", { name: "CONTINUE" }).click();
  await expect(page.locator("#pauseScreen")).toBeHidden();
  expect((await snapshot(page)).mode).toBe("playing");
});

test("mobile touch controls move the player and trigger an action", async ({ page, isMobile }) => {
  test.skip(!isMobile, "Touch controls are covered by the mobile Chromium project.");
  const pageErrors = [];
  page.on("pageerror", (error) => pageErrors.push(error.message));
  await page.goto("/");
  await page.getByRole("button", { name: "BEGIN THE JOURNEY" }).click();
  await expect(page.locator("#mobileControls")).toBeVisible();

  const before = await snapshot(page);
  const right = page.getByRole("button", { name: "Move right" });
  await right.dispatchEvent("pointerdown", { pointerId: 7, pointerType: "touch", isPrimary: true, bubbles: true });
  await page.waitForTimeout(420);
  await right.dispatchEvent("pointerup", { pointerId: 7, pointerType: "touch", isPrimary: true, bubbles: true });
  const after = await snapshot(page);
  expect(after.player.x).toBeGreaterThan(before.player.x + 20);

  await page.getByRole("button", { name: "Light pulse" }).dispatchEvent("pointerdown", {
    pointerId: 8, pointerType: "touch", isPrimary: true, bubbles: true
  });
  expect((await snapshot(page)).mode).toBe("playing");
  expect(pageErrors).toEqual([]);
});
