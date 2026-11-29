// Bundle once, render many stills. Called by tools/preview.py (which sets TMP to .cache/).
// usage: node tools/stills.mjs <outDir> <scale> <frame> [frame...]
// Browser: REMOTION_BROWSER_EXECUTABLE wins; else a local Chrome/Edge when Remotion's own browser is missing
// (saves the ~150 MB download on slow networks); else Remotion downloads its pinned headless shell.
import { bundle } from "@remotion/bundler";
import { openBrowser, renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";

const [outDir, scale, ...frames] = process.argv.slice(2);

const bundled = path.join(
  "node_modules",
  ".remotion",
  "chrome-headless-shell",
  "chrome-headless-shell-win64",
  "chrome-headless-shell.exe",
);
const local = [
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
].find((p) => fs.existsSync(p));
const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE || (fs.existsSync(bundled) ? null : local || null);
if (browserExecutable) console.log(`browser: ${browserExecutable}`);

const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), onProgress: () => undefined });
const browser = await openBrowser("chrome", { browserExecutable });
const composition = await selectComposition({ serveUrl, id: "Main", inputProps: {}, puppeteerInstance: browser });
for (const f of frames.map(Number)) {
  const output = path.join(outDir, `still_${String(f).padStart(5, "0")}.png`);
  await renderStill({ composition, serveUrl, frame: f, output, scale: Number(scale), puppeteerInstance: browser, overwrite: true });
  console.log(output);
}
await browser.close({ silent: true });