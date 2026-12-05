import { expect, test } from "@playwright/test";

// Requires the API (127.0.0.1:8000) with the Centinela demo data loaded.
test("search a faena, open its ficha and see sourced data", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("searchbox", { name: "Nombre de la faena" }).fill("centinela");
  await page.getByRole("button", { name: "Buscar" }).click();
  await page.getByRole("link", { name: /MINERA CENTINELA/ }).click();

  await expect(page.getByRole("heading", { name: "MINERA CENTINELA" })).toBeVisible();
  await expect(page.getByTestId("summary")).toContainText("fiscalizaciones");
  await expect(page.getByTestId("summary")).toContainText("809");

  const proceeding = page.getByTestId("proceeding").first();
  await expect(proceeding).toContainText("D-254-2022");
  await expect(proceeding).toContainText("809 UTA");
  await expect(proceeding).toContainText("31/1997");
  await expect(proceeding).toContainText("pagada");

  const link = proceeding.getByRole("link", { name: /fuente/ });
  await expect(link).toHaveAttribute("href", /^https:\/\/snifa\.sma\.gob\.cl\//);
  await expect(page.getByTestId("timeline-svg").locator("circle").first()).toBeVisible();
  await expect(page.getByTestId("year-bars")).toBeVisible();
});

test("home lists the faenas available and explains the service", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("link", { name: /MINERA CENTINELA/ })).toBeVisible();
  await expect(page.getByText("Planificado").first()).toBeVisible();
});

test("unknown search shows an empty message", async ({ page }) => {
  await page.goto("/?q=zzzzzz");
  await expect(page.getByText("No se encontraron faenas")).toBeVisible();
});

test("screenshots for the docs", async ({ page }) => {
  await page.setViewportSize({ width: 1200, height: 900 });
  await page.goto("/");
  await page.screenshot({ path: "../docs/capturas/01-inicio.png", fullPage: true });
  await page.getByRole("link", { name: /MINERA CENTINELA/ }).click();
  await page.waitForSelector("[data-testid=timeline-svg]");
  await page.screenshot({ path: "../docs/capturas/02-ficha.png", fullPage: true });
});
