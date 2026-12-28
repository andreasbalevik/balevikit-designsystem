// Screenshots per site in sites.yml, using system Chrome.
// Front page (desktop+mobile full-page) plus up to MAX_SUBPAGES key subpages
// discovered from header/nav links (DOM order, same origin).
// Usage: node capture.mjs [--slug <slug>] [--subpages-only]
// Output: ../../static/screenshots/<slug>[-...]-{desktop,mobile}.png
//         + <slug>.manifest.json (front + subpages, reuse without re-crawl)
import { readFileSync, writeFileSync, existsSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const OUT = join(ROOT, "static", "screenshots");
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const MAX_SUBPAGES = 4;

function loadSites() {
  const sites = [];
  let current = null;
  for (const raw of readFileSync(join(ROOT, "sites.yml"), "utf8").split("\n")) {
    const line = raw.trim();
    if (line.startsWith("- slug:")) { current = { slug: line.split(":")[1].trim() }; sites.push(current); }
    else if (current && line && !line.startsWith("#") && line.includes(":")) {
      const i = line.indexOf(":");
      current[line.slice(0, i).trim()] = line.slice(i + 1).trim();
    }
  }
  return sites.filter((s) => s.enabled === "true");
}

function slugifyPath(pathname) {
  const clean = pathname.replace(/\/+$/, "").replace(/^\/+/, "");
  if (!clean) return "front";
  return clean.split("/").filter(Boolean).map((s) =>
    s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "")
      .replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40) || "x"
  ).join("--").slice(0, 80) || "front";
}

async function shoot(browser, url, base, label) {
  let ok = true;
  for (const [name, viewport] of [["desktop", { width: 1440, height: 900 }], ["mobile", { width: 390, height: 844, isMobile: true }]]) {
    const out = join(OUT, `${base}-${name}.png`);
    try {
      const page = await browser.newPage();
      await page.setViewport({ ...viewport, deviceScaleFactor: 1 });
      await page.goto(url, { waitUntil: "networkidle2", timeout: 60000 });
      await new Promise((r) => setTimeout(r, 2500));
      const dismissed = await page.evaluate(() => {
        const btns = [...document.querySelectorAll("button, a, input[type=button], input[type=submit]")];
        const pat = /avvis|avslå|bare nødvendig|kun nødvendig|decline|reject|necessary.only/i;
        const hit = btns.find((b) => pat.test((b.innerText || b.value || "").trim()));
        if (hit) { hit.click(); return (hit.innerText || hit.value || "").trim().slice(0, 40); }
        return null;
      });
      if (dismissed) await new Promise((r) => setTimeout(r, 2000));
      await page.screenshot({ path: out, fullPage: true });
      await page.close();
      console.log("OK  ", out);
    } catch (e) { ok = false; console.error("FAIL", label, name, String(e).split("\n")[0]); }
  }
  return ok;
}

const only = process.argv.includes("--slug") ? process.argv[process.argv.indexOf("--slug") + 1] : null;
const subpagesOnly = process.argv.includes("--subpages-only");
const sites = loadSites().filter((s) => !only || s.slug === only);
if (!sites.length) { console.error("no matching enabled sites"); process.exit(1); }
mkdirSync(OUT, { recursive: true });

const browser = await puppeteer.launch({
  executablePath: CHROME,
  args: ["--no-sandbox", "--disable-dev-shm-usage", "--hide-scrollbars"],
});
let failed = 0;
for (const site of sites) {
  const manifestPath = join(OUT, `${site.slug}.manifest.json`);
  let manifest = { slug: site.slug, front: site.url, captured_at: new Date().toISOString().slice(0, 10), subpages: [] };
  try {
    if (subpagesOnly && existsSync(manifestPath)) manifest = JSON.parse(readFileSync(manifestPath, "utf8"));
  } catch { /* rebuild */ }
  if (!subpagesOnly) {
    if (!await shoot(browser, site.url, site.slug, site.slug)) failed++;
  }
  const probe = await browser.newPage();
  let links = [];
  try {
    await probe.goto(site.url, { waitUntil: "networkidle2", timeout: 60000 });
    await new Promise((r) => setTimeout(r, 2000));
    links = await probe.evaluate((front) => {
      const nav = [...document.querySelectorAll("header a[href], nav a[href]")];
      const all = nav.length ? nav : [...document.querySelectorAll("main a[href]")];
      const seen = new Set(), out = [];
      const base = new URL(front);
      const skipPath = /^\/[a-z]{2}\/?$/i;
      const skipLogin = /logg.?inn|login|log-in|signin|sign-in|min.?side|dine.?sider|my.?page|account|profil/i;
      for (const a of all) {
        try {
          const u = new URL(a.getAttribute("href"), front);
          if (u.origin !== base.origin) continue;
          const key = u.pathname.replace(/\/+$/, "") || "/";
          if (key === "/" || seen.has(key)) continue;
          if (skipPath.test(key)) continue;
          if (skipLogin.test(key) || skipLogin.test((a.innerText || ""))) continue;
          if (/\.(pdf|jpg|jpeg|png|svg|zip|xml|json|css|js)$/i.test(key)) continue;
          seen.add(key);
          out.push({ url: u.origin + u.pathname, label: (a.innerText || "").trim().replace(/\s+/g, " ").slice(0, 60) });
          if (out.length >= 12) break;
        } catch { /* skip bad href */ }
      }
      return out;
    }, site.url);
  } catch (e) { console.error("FAIL", site.slug, "nav-discovery", String(e).split("\n")[0]); }
  await probe.close();
  const picked = links.slice(0, MAX_SUBPAGES);
  manifest.front = site.url;
  manifest.captured_at = new Date().toISOString().slice(0, 10);
  manifest.subpages = [];
  for (const sub of picked) {
    const base = `${site.slug}--${slugifyPath(new URL(sub.url).pathname)}`;
    const ok = await shoot(browser, sub.url, base, `${site.slug}: ${sub.label || sub.url}`);
    manifest.subpages.push({ url: sub.url, label: sub.label, base, ok });
    if (!ok) failed++;
  }
  writeFileSync(manifestPath, JSON.stringify(manifest, null, 2) + "\n");
  console.log(`manifest ${site.slug}: ${manifest.subpages.filter((s) => s.ok).length}/${picked.length} subpages`);
}
await browser.close();
process.exit(failed ? 1 : 0);
