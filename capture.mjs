#!/usr/bin/env node
// Capture mockup screenshots through Chrome DevTools Protocol so 390x844 uses a true mobile viewport.
// Usage: node mockups/capture.mjs [name ...]
// Requires a local server at http://127.0.0.1:8765 (python3 -m http.server 8765 --bind 127.0.0.1 --directory mockups).

import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync, rmSync, mkdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = dirname(fileURLToPath(import.meta.url));
const OUT = join(ROOT, "screenshots");
const BASE = process.env.MOCKUP_BASE || "http://127.0.0.1:8765";
const CHROME = process.env.CHROME_BIN || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const PORT = 9333;

const SHOTS = [
  // Primary pages, 1440x900
  { name: "home", url: "home.html", w: 1440, h: 900 },
  { name: "dashboard", url: "dashboard.html", w: 1440, h: 900 },
  { name: "assessment-wizard", url: "assessment-wizard.html", w: 1440, h: 900 },
  { name: "live-assessment", url: "live-assessment.html", w: 1440, h: 900 },
  { name: "findings", url: "findings.html", w: 1440, h: 900 },
  { name: "finding-detail", url: "finding-detail.html", w: 1440, h: 900 },
  { name: "vendor-network", url: "vendor-network.html", w: 1440, h: 900 },
  { name: "knowledge", url: "knowledge.html", w: 1440, h: 900 },
  { name: "supply-chain", url: "supply-chain.html", w: 1440, h: 900 },
  { name: "api-access", url: "api-access.html", w: 1440, h: 900 },
  { name: "trust-page", url: "trust-page.html", w: 1440, h: 900 },
  { name: "settings", url: "settings.html", w: 1440, h: 900 },
  { name: "mobile", url: "mobile.html", w: 1440, h: 900 },
  // Mobile, 390x844
  { name: "home-mobile", url: "home.html", w: 390, h: 844, mobile: true },
  { name: "findings-mobile", url: "findings.html", w: 390, h: 844, mobile: true },
  // Supplemental states
  { name: "vendor-network-dialog", url: "vendor-network.html?dialog=request", w: 1440, h: 900 },
  { name: "knowledge-dialog", url: "knowledge.html?dialog=add-knowledge", w: 1440, h: 900 },
  { name: "supply-chain-devices", url: "supply-chain.html?tab=devices", w: 1440, h: 900 },
  { name: "api-access-webhooks", url: "api-access.html?tab=webhooks", w: 1440, h: 900 },
  { name: "api-access-mcp", url: "api-access.html?tab=mcp", w: 1440, h: 900 },
  { name: "api-access-new-token", url: "api-access.html?dialog=dlg-token", w: 1440, h: 900 },
  { name: "api-access-webhook-dialog", url: "api-access.html?tab=webhooks&dialog=dlg-webhook", w: 1440, h: 900 },
  { name: "settings-members", url: "settings.html?tab=members", w: 1440, h: 900 },
  { name: "settings-trust-page", url: "settings.html?tab=trust", w: 1440, h: 900 },
  { name: "settings-models", url: "settings.html?tab=models", w: 1440, h: 900 },
  { name: "settings-audit", url: "settings.html?tab=audit", w: 1440, h: 900 },
  { name: "assessment-wizard-review", url: "assessment-wizard.html?step=4", w: 1440, h: 900 },
  { name: "findings-board", url: "findings.html?tab=board", w: 1440, h: 900 },
  { name: "command-palette", url: "dashboard.html?palette=1", w: 1440, h: 900 },
  { name: "index", url: "index.html", w: 1440, h: 900 },
];

const args = process.argv.slice(2);
const selected = args.length ? SHOTS.filter((s) => args.includes(s.name)) : SHOTS;
mkdirSync(OUT, { recursive: true });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function waitForPort() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${PORT}/json/version`);
      if (r.ok) return await r.json();
    } catch {}
    await sleep(200);
  }
  throw new Error("Chrome remote debugging port did not open");
}

class CDP {
  constructor(ws) {
    this.ws = ws;
    this.id = 0;
    this.pending = new Map();
    this.events = [];
    ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message)); else resolve(msg.result);
      } else if (msg.method) {
        this.events.push(msg.method);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
}

const profile = mkdtempSync(join(tmpdir(), "mockup-chrome-"));
const chrome = spawn(CHROME, [
  "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check",
  "--disable-extensions", "--disable-background-networking", "--disable-component-update",
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, "about:blank",
], { stdio: "ignore" });

let failed = 0;
try {
  await waitForPort();
  for (const shot of selected) {
    try {
      const targetRes = await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: "PUT" });
      const target = await targetRes.json();
      const ws = new WebSocket(target.webSocketDebuggerUrl);
      await new Promise((res, rej) => { ws.addEventListener("open", res); ws.addEventListener("error", rej); });
      const cdp = new CDP(ws);
      await cdp.send("Page.enable");
      await cdp.send("Emulation.setDeviceMetricsOverride", {
        width: shot.w, height: shot.h, deviceScaleFactor: 1, mobile: !!shot.mobile,
      });
      if (shot.mobile) {
        await cdp.send("Emulation.setTouchEmulation").catch(() => {});
      }
      await cdp.send("Page.navigate", { url: `${BASE}/${shot.url}` });
      for (let i = 0; i < 40; i++) {
        if (cdp.events.includes("Page.loadEventFired")) break;
        await sleep(100);
      }
      await sleep(shot.url.includes("index") || shot.url.includes("mobile") ? 1000 : 350);
      if (shot.mobile) {
        const metrics = await cdp.send("Runtime.evaluate", {
          expression: "JSON.stringify({sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth})",
          returnByValue: true,
        });
        const m = JSON.parse(metrics.result.value);
        if (m.sw > m.cw) { console.error = console.error; console.log(`OVERFLOW ${shot.name}: scrollWidth ${m.sw} > clientWidth ${m.cw}`); failed++; }
      }
      const { data } = await cdp.send("Page.captureScreenshot", { format: "png", captureBeyondViewport: false });
      writeFileSync(join(OUT, `${shot.name}.png`), Buffer.from(data, "base64"));
      console.log(`captured ${shot.name}.png (${shot.w}x${shot.h})`);
      ws.close();
      await fetch(`http://127.0.0.1:${PORT}/json/close/${target.id}`).catch(() => {});
    } catch (err) {
      failed++;
      console.error(`FAILED ${shot.name}: ${err.message}`);
    }
  }
} finally {
  chrome.kill("SIGTERM");
  await sleep(300);
  try { rmSync(profile, { recursive: true, force: true }); } catch {}
}
process.exit(failed ? 1 : 0);
