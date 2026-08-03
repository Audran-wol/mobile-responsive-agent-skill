import { expect, test, type Page } from "@playwright/test";

const targetUrl = process.env.RESPONSIVE_TEST_URL ?? "/";
const viewports = [
  { name: "minimum-reflow", width: 320, height: 568 },
  { name: "compact-android", width: 360, height: 800 },
  { name: "compact-ios", width: 390, height: 844 },
  { name: "large-phone", width: 430, height: 932 },
  { name: "tablet-portrait", width: 768, height: 1024 },
  { name: "tablet-landscape", width: 1024, height: 768 },
  { name: "desktop", width: 1440, height: 900 },
];

async function pageOverflow(page: Page) {
  return page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
}

async function visibleOutOfViewport(page: Page) {
  return page.evaluate(() => {
    const candidates = Array.from(document.querySelectorAll<HTMLElement>(
      "button, a[href], input, select, textarea, [role='button'], [role='tab'], [role='dialog'], [data-mobile-critical]",
    ));
    return candidates
      .filter((element) => {
        const style = getComputedStyle(element);
        if (style.display === "none" || style.visibility === "hidden" || Number(style.opacity) === 0) return false;
        const rect = element.getBoundingClientRect();
        if (rect.width === 0 || rect.height === 0) return false;
        return rect.right > window.innerWidth + 1 || rect.left < -1;
      })
      .map((element) => ({
        tag: element.tagName,
        text: (element.innerText || element.getAttribute("aria-label") || "").trim().slice(0, 80),
        rect: element.getBoundingClientRect().toJSON(),
      }));
  });
}

async function undersizedControls(page: Page) {
  return page.evaluate(() => {
    const candidates = Array.from(document.querySelectorAll<HTMLElement>(
      "button, input:not([type='hidden']), select, textarea, [role='button'], [role='tab']",
    ));
    return candidates
      .filter((element) => {
        const style = getComputedStyle(element);
        if (style.display === "none" || style.visibility === "hidden") return false;
        const rect = element.getBoundingClientRect();
        if (rect.width === 0 || rect.height === 0) return false;
        // Report rather than blindly fail inline/exception cases in project adaptation.
        return rect.width < 24 || rect.height < 24;
      })
      .map((element) => ({
        tag: element.tagName,
        text: (element.innerText || element.getAttribute("aria-label") || "").trim().slice(0, 80),
        width: Math.round(element.getBoundingClientRect().width),
        height: Math.round(element.getBoundingClientRect().height),
      }));
  });
}

for (const viewport of viewports) {
  test(`${viewport.name}: mobile hard gates`, async ({ page }, testInfo) => {
    await page.setViewportSize({ width: viewport.width, height: viewport.height });
    await page.goto(targetUrl);
    await expect(page.getByRole("main")).toBeVisible();

    const overflow = await pageOverflow(page);
    expect(overflow.scrollWidth, `Page-level overflow at ${viewport.width}px`).toBeLessThanOrEqual(overflow.clientWidth + 1);

    const clipped = await visibleOutOfViewport(page);
    expect(clipped, `Visible controls/surfaces outside viewport: ${JSON.stringify(clipped)}`).toEqual([]);

    const smallTargets = await undersizedControls(page);
    await testInfo.attach(`undersized-controls-${viewport.name}`, {
      body: JSON.stringify(smallTargets, null, 2),
      contentType: "application/json",
    });

    // Add data-mobile-primary to the product's primary mobile task/action.
    const primary = page.locator("[data-mobile-primary]");
    if (await primary.count()) await expect(primary.first()).toBeVisible();

    await page.screenshot({
      path: `test-results/responsive-${viewport.name}.png`,
      fullPage: true,
    });
  });
}

test("keyboard focus remains visible and ordered", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(targetUrl);

  for (let index = 0; index < 40; index += 1) {
    await page.keyboard.press("Tab");
    const state = await page.evaluate(() => {
      const element = document.activeElement as HTMLElement | null;
      if (!element || element === document.body) return null;
      const rect = element.getBoundingClientRect();
      return {
        tag: element.tagName,
        name: (element.innerText || element.getAttribute("aria-label") || "").trim().slice(0, 80),
        top: rect.top,
        bottom: rect.bottom,
        viewportHeight: window.innerHeight,
      };
    });
    if (!state) continue;
    expect(state.bottom, JSON.stringify(state)).toBeGreaterThan(0);
    expect(state.top, JSON.stringify(state)).toBeLessThan(state.viewportHeight);
  }
});

test("compact overlay contract template", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(targetUrl);

  // Replace this trigger with a product-specific filter/history/date trigger.
  const trigger = page.locator("[data-mobile-overlay-trigger]").first();
  if (!(await trigger.count())) test.skip();

  await trigger.click();
  const dialog = page.getByRole("dialog");
  await expect(dialog).toBeVisible();
  const rect = await dialog.boundingBox();
  expect(rect).not.toBeNull();
  if (rect) {
    expect(rect.x).toBeGreaterThanOrEqual(-1);
    expect(rect.x + rect.width).toBeLessThanOrEqual(391);
    expect(rect.y).toBeGreaterThanOrEqual(-1);
    expect(rect.y + rect.height).toBeLessThanOrEqual(845);
  }
  await expect(dialog.getByRole("button", { name: /close|cancel|done|back/i }).first()).toBeVisible();
});
