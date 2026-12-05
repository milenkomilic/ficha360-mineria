import { expect, test } from "@playwright/test";

// Requires the API (127.0.0.1:8000) with the Centinela demo data loaded.
test("search a faena, open its ficha and see sourced data", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("searchbox", { name: "Nombre de la faena" }).fill("centinela");
  await page.getByRole("button", { name: "Buscar" }).click();
  await page.getByRole("link", { name: "MINERA CENTINELA" }).click();

  await expect(page.getByRole("heading", { name: "MINERA CENTINELA" })).toBeVisible();
  await expect(page.getByTestId("summary")).toContainText("6 fiscalizaciones");

  const proceeding = page.getByTestId("proceeding").first();
  await expect(proceeding).toContainText("D-254-2022");
  await expect(proceeding).toContainText("809");
  await expect(proceeding).toContainText("31/1997");

  const link = proceeding.getByRole("link", { name: /fuente/ });
  await expect(link).toHaveAttribute("href", /^https:\/\/snifa\.sma\.gob\.cl\//);
  await expect(page.getByTestId("timeline").locator("li").first()).toBeVisible();
});

test("unknown search shows an empty message", async ({ page }) => {
  await page.goto("/?q=zzzzzz");
  await expect(page.getByText("No se encontraron faenas")).toBeVisible();
});
