// Validate every Mermaid source with the official parser.
// Setup (once):  cd tools/diagramas && npm install
// Run:           node tools/diagramas/check.mjs
import { JSDOM } from "jsdom";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const dom = new JSDOM("<!doctype html><html><body></body></html>");
for (const k of ["window", "document", "Element", "HTMLElement", "Node", "DocumentFragment", "SVGElement", "DOMParser", "navigator", "getComputedStyle"]) {
  try { globalThis[k] = k === "window" ? dom.window : dom.window[k]; } catch { /* read-only globals in some Node versions */ }
}
const { default: mermaid } = await import("mermaid");
mermaid.initialize({ startOnLoad: false });

const here = path.dirname(fileURLToPath(import.meta.url));
const dir = path.resolve(here, "../../docs/arquitectura/diagramas");
let bad = 0;
for (const file of fs.readdirSync(dir).filter((f) => f.endsWith(".mmd")).sort()) {
  try {
    await mermaid.parse(fs.readFileSync(path.join(dir, file), "utf8"));
    console.log("OK  ", file);
  } catch (e) {
    bad++;
    console.log("FAIL", file, "\n     " + String(e.message).split("\n").slice(0, 4).join("\n     "));
  }
}
process.exit(bad ? 1 : 0);
