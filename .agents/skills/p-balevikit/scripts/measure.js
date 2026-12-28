// Browser: measurePage(document, innerWidth)
// Node:    node measure.js <fixture.html> [width]
//          node measure.js --self-test
//
// The browser call scrolls the rendered page first, then returns warnings
// and the computed surface of each top-level section.

const SURFACE_COLORS = {
  "neutral/default": "rgb(255, 255, 255)",
  "neutral/subtle": "rgb(244, 243, 241)",
  "neutral/tinted": "rgb(232, 230, 227)",
  "neutral/strong": "rgb(43, 42, 41)",
  "neutral/dark": "rgb(27, 26, 25)",
  "primary/default": "rgb(255, 255, 255)",
  "primary/subtle": "rgb(230, 240, 234)",
  "primary/tinted": "rgb(204, 224, 210)",
  "primary/strong": "rgb(43, 84, 58)",
  "primary/dark": "rgb(22, 42, 30)",
  "support/default": "rgb(255, 255, 255)",
  "support/subtle": "rgb(244, 236, 224)",
  "support/tinted": "rgb(232, 214, 190)",
  "support/strong": "rgb(140, 109, 70)",
  "support/dark": "rgb(48, 36, 24)",
};

function measurePage(doc, viewportWidth) {
  const view = Number(viewportWidth) || (typeof innerWidth === "number" ? innerWidth : 1280);
  const main = doc.querySelector("main");
  if (!main) {
    return { route: reviewRoute(doc), hero: null, width: view, overflow: 0, broken: [], observations: [], warnings: ["Missing main"], surfaces: [] };
  }
  const warnings = [];
  const observations = [];
  const sections = [...main.children].filter((el) => el.tagName === "SECTION" || el.tagName === "HEADER");
  const surfaces = [];
  for (const [i, section] of sections.entries()) {
    const label = textOf(section.querySelector("h1, h2")) || String(i);
    const painted = styleOf(section);
    surfaces.push({
      label,
      tone: readTone(section),
      surface: readSurface(section),
      bg: painted.backgroundColor,
      fg: painted.color,
    });
    if (i && !transparent(painted.backgroundColor) && painted.backgroundColor === styleOf(sections[i - 1]).backgroundColor) {
      observations.push("Shared surface: " + label);
    }
    for (const grid of section.querySelectorAll(".grid")) {
      const count = grid.children.length;
      const columns = styleOf(grid).gridTemplateColumns.split(" ").filter(Boolean).length;
      if (columns > 1 && count > columns && count % columns === 1) {
        warnings.push("Single last item: " + label);
      }
      const mixed = mixedOrientation(grid);
      if (mixed) warnings.push("Mixed card orientation: " + label);
    }
    const portrait = section.querySelector("img.rounded-full");
    const heading = section.querySelector("h2");
    if (portrait && heading && view < 768 &&
        portrait.getBoundingClientRect().top > heading.getBoundingClientRect().bottom) {
      warnings.push("Portrait after copy: " + label);
    }
  }
  observations.push(...circularCtas(doc, sections));
  return {
    route: reviewRoute(doc),
    hero: sections.length ? attr(sections[0], "data-hero-variant") : null,
    width: view,
    overflow: Math.max(0, scrollWidthOf(doc, view) - view),
    broken: [...main.querySelectorAll("img")].filter((img) => !img.naturalWidth).map((img) => img.currentSrc || img.src),
    warnings,
    observations,
    surfaces,
  };
}

function styleOf(el) {
  if (el && typeof el.computedStyle === "function") return el.computedStyle();
  return getComputedStyle(el);
}

function textOf(el) {
  return (el && el.textContent ? el.textContent : "").trim();
}

function attr(el, name) {
  if (!el || !el.getAttribute) return null;
  const value = el.getAttribute(name);
  return value === null || value === "" ? null : value;
}

function flagged(el, name) {
  if (!el || !el.hasAttribute || !el.hasAttribute(name)) return false;
  const value = el.getAttribute(name);
  return value !== "false" && value !== "0";
}

function classTokens(el) {
  return (attr(el, "class") || "").split(/\s+/).filter(Boolean);
}

function readTone(section) {
  const tone = attr(section, "data-tone") || attr(section, "data-color");
  return tone === "neutral" || tone === "primary" || tone === "support" ? tone : null;
}

function readSurface(section) {
  const explicit = attr(section, "data-surface");
  if (explicit) return explicit;
  if (flagged(section, "data-dark") || attr(section, "data-color-scheme") === "dark" || classTokens(section).includes("dark")) {
    return "dark";
  }
  if (flagged(section, "data-tinted") || classTokens(section).includes("tinted")) return "tinted";
  if (flagged(section, "data-quiet") || classTokens(section).includes("quiet")) return "subtle";
  return null;
}

function transparent(color) {
  if (!color) return true;
  const compact = String(color).replace(/\s/g, "").toLowerCase();
  return compact === "transparent" || compact === "rgba(0,0,0,0)";
}

function imageRatio(img) {
  const width = Number(img.naturalWidth || img.width || 0);
  const height = Number(img.naturalHeight || img.height || 0);
  if (!width || !height) return null;
  return width / height;
}

function mixedOrientation(grid) {
  const ratios = [...grid.querySelectorAll("img")].map(imageRatio).filter((ratio) => ratio);
  if (ratios.length < 2) return false;
  const portrait = ratios.some((ratio) => ratio < 0.95);
  const landscape = ratios.some((ratio) => ratio > 1.05);
  const min = Math.min(...ratios);
  const max = Math.max(...ratios);
  return portrait && landscape && max / min >= 1.45;
}

function isCta(el) {
  if (!el || !el.tagName) return false;
  if (el.tagName === "BUTTON") return true;
  if (el.tagName !== "A") return false;
  if (classTokens(el).some((token) => /button|cta|^btn(-|$)/i.test(token))) return true;
  const parent = el.parentElement;
  const parentClass = parent ? classTokens(parent).join(" ") : "";
  return /actions|cta|buttons/i.test(parentClass);
}

function reviewRoute(doc) {
  if (typeof location !== "undefined" && location && location.pathname) return location.pathname;
  const root = doc.documentElement;
  const marked = root && root.getAttribute && root.getAttribute("data-path");
  return marked || "/";
}

function pagePath(doc) {
  const root = doc.documentElement;
  const marked = root && root.getAttribute && root.getAttribute("data-path");
  if (marked) return stripSlash(marked);
  if (typeof location !== "undefined" && location && location.pathname) return stripSlash(location.pathname);
  return "/";
}

function stripSlash(path) {
  const value = String(path || "").trim();
  if (value.length > 1 && value.endsWith("/")) return value.slice(0, -1);
  return value || "/";
}

function isHome(path) {
  return path === "/" || path === "/index.html";
}

function normalizeHref(href, currentPath) {
  if (!href) return "";
  const raw = String(href).trim();
  if (/^(mailto:|tel:|javascript:)/i.test(raw)) return "";
  if (/^https?:\/\//i.test(raw)) {
    try {
      const url = new URL(raw);
      return url.origin + stripSlash(url.pathname) + url.search + url.hash;
    } catch (error) {
      return "";
    }
  }
  let path = raw.startsWith("#") ? currentPath + raw : raw;
  if (!path.startsWith("/") && !path.startsWith("#")) {
    const dir = currentPath.endsWith("/") ? currentPath : currentPath.replace(/[^/]*$/, "");
    path = (dir || "/") + path;
  }
  const hashAt = path.indexOf("#");
  const hash = hashAt >= 0 ? path.slice(hashAt) : "";
  let base = hashAt >= 0 ? path.slice(0, hashAt) : path;
  const queryAt = base.indexOf("?");
  const search = queryAt >= 0 ? base.slice(queryAt) : "";
  if (queryAt >= 0) base = base.slice(0, queryAt);
  return stripSlash(base || "/") + search + hash;
}

function circularCtas(doc, sections) {
  if (!sections.length) return [];
  const current = pagePath(doc);
  const hero = sections[0];
  const headerCtas = siteControls(doc).flatMap((region) => [...region.querySelectorAll("a, button")]).filter(isCta);
  const headerUrls = new Set(headerCtas.map((el) => normalizeHref(el.getAttribute("href"), current)).filter(Boolean));
  const warnings = [];
  const seen = new Set();
  for (const link of [...hero.querySelectorAll("a, button")].filter(isCta)) {
    const target = normalizeHref(link.getAttribute("href"), current);
    if (!target || seen.has(target)) continue;
    seen.add(target);
    if (headerUrls.has(target) || repeatsHomepage(target, current)) {
      warnings.push("Circular or duplicate CTA: " + target);
    }
  }
  return warnings;
}

function siteControls(doc) {
  return [...doc.querySelectorAll("header, nav, [data-site-header]")].filter((el) => !el.closest("main"));
}

function repeatsHomepage(target, currentPath) {
  if (!isHome(currentPath) || target.startsWith("http")) return false;
  const hashAt = target.indexOf("#");
  if (hashAt <= 0) return false;
  const path = target.slice(0, hashAt);
  if (!path || path === currentPath) return false;
  const segments = path.split("/").filter(Boolean);
  if (segments.length !== 1) return false;
  return !/^(kontakt|contact|om-oss|om|about|personvern|privacy|cookies|vilkar|terms)$/i.test(segments[0]);
}

function scrollWidthOf(doc, view) {
  const root = doc.documentElement;
  if (root && typeof root.scrollWidth === "number" && root.scrollWidth > 0) return root.scrollWidth;
  return view;
}

function parseHtml(html) {
  const source = String(html).replace(/<!--[\s\S]*?-->/g, "").replace(/<!DOCTYPE[^>]*>/gi, "");
  const root = new Node("#document", {});
  const stack = [root];
  const re = /<\/([A-Za-z0-9]+)>|<([A-Za-z0-9]+)([^>]*)>|([^<]+)/g;
  const voidTags = new Set(["img", "br", "hr", "meta", "link", "input", "source", "wbr", "area", "base", "col", "embed", "track"]);
  let match;
  while ((match = re.exec(source))) {
    if (match[1]) {
      const name = match[1].toLowerCase();
      while (stack.length > 1 && stack[stack.length - 1].tagName !== name.toUpperCase()) stack.pop();
      if (stack.length > 1) stack.pop();
      continue;
    }
    if (match[2]) {
      const name = match[2].toLowerCase();
      const node = new Node(name, parseAttrs(match[3] || ""), stack[stack.length - 1]);
      stack[stack.length - 1].childNodes.push(node);
      const selfClosing = /\/\s*$/.test(match[3] || "") || voidTags.has(name);
      if (!selfClosing) stack.push(node);
      continue;
    }
    const text = match[4];
    if (text && text.trim()) stack[stack.length - 1].childNodes.push({ textContent: text, _text: text });
  }
  return {
    documentElement: root.querySelector("html") || root,
    body: root.querySelector("body"),
    querySelector: (selector) => root.querySelector(selector),
    querySelectorAll: (selector) => root.querySelectorAll(selector),
  };
}

function parseAttrs(raw) {
  const attrs = {};
  const re = /([:@\w-]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?/g;
  let match;
  while ((match = re.exec(raw))) attrs[match[1].toLowerCase()] = match[2] ?? match[3] ?? match[4] ?? "";
  return attrs;
}

class Node {
  constructor(tag, attrs, parent) {
    this.tagName = tag === "#document" ? "#DOCUMENT" : tag.toUpperCase();
    this.attrs = attrs || {};
    this.parentElement = parent || null;
    this.childNodes = [];
  }

  get children() {
    return this.childNodes.filter((node) => node.tagName);
  }

  get textContent() {
    return this.childNodes.map((node) => (node.tagName ? node.textContent : node._text || "")).join("");
  }

  get src() {
    return this.attrs.src || "";
  }

  get naturalWidth() {
    return numberAttr(this, "data-natural-width", "width");
  }

  get naturalHeight() {
    return numberAttr(this, "data-natural-height", "height");
  }

  get width() {
    return this.naturalWidth;
  }

  get height() {
    return this.naturalHeight;
  }

  getAttribute(name) {
    const value = this.attrs[String(name).toLowerCase()];
    return value === undefined ? null : value;
  }

  hasAttribute(name) {
    return this.getAttribute(name) !== null;
  }

  querySelector(selector) {
    return this.querySelectorAll(selector)[0] || null;
  }

  querySelectorAll(selector) {
    return queryAll(this, selector);
  }

  closest(selector) {
    let node = this;
    while (node) {
      if (matchSimple(node, selector)) return node;
      node = node.parentElement;
    }
    return null;
  }

  getBoundingClientRect() {
    return {
      top: Number(this.attrs["data-top"] || 0),
      bottom: Number(this.attrs["data-bottom"] || 0),
      left: 0,
      right: 0,
      width: Number(this.attrs.width || 0),
      height: Number(this.attrs.height || 0),
    };
  }

  computedStyle() {
    const inline = inlineStyle(this.attrs.style || "");
    const tone = this.attrs["data-tone"] || "neutral";
    let surface = this.attrs["data-surface"];
    if (!surface && (this.attrs["data-dark"] === "true" || this.attrs["data-color-scheme"] === "dark")) surface = "dark";
    if (!surface && this.attrs["data-tinted"] === "true") surface = "tinted";
    if (!surface && this.attrs["data-quiet"] === "true") surface = "subtle";
    surface = surface || "default";
    const key = tone + "/" + surface;
    return {
      backgroundColor: inline["background-color"] || SURFACE_COLORS[key] || "rgba(0, 0, 0, 0)",
      color: inline.color || (surface === "strong" || surface === "dark" ? "rgb(255, 255, 255)" : "rgb(32, 32, 32)"),
      gridTemplateColumns: this.attrs["data-columns"] || "1fr",
    };
  }
}

function numberAttr(node, primary, fallback) {
  const value = node.attrs[primary] ?? node.attrs[fallback];
  return value === undefined || value === "" ? 0 : Number(value);
}

function inlineStyle(style) {
  const parsed = {};
  for (const part of String(style).split(";")) {
    const index = part.indexOf(":");
    if (index === -1) continue;
    parsed[part.slice(0, index).trim().toLowerCase()] = part.slice(index + 1).trim();
  }
  return parsed;
}

function queryAll(scope, selector) {
  const results = [];
  for (const alternative of String(selector).split(",")) {
    const chain = tokenizeChain(alternative.trim());
    if (!chain.length) continue;
    let pool = [scope];
    for (const part of chain) {
      const next = [];
      for (const node of pool) {
        const candidates = part.child ? node.children || [] : descendants(node);
        for (const candidate of candidates) {
          if (matchSimple(candidate, part.sel)) next.push(candidate);
        }
      }
      pool = next;
    }
    results.push(...pool);
  }
  return results;
}

function descendants(node) {
  const found = [];
  const walk = (current) => {
    for (const child of current.children || []) {
      found.push(child);
      walk(child);
    }
  };
  walk(node);
  return found;
}

function tokenizeChain(selector) {
  const tokens = [];
  const re = /(:scope|[>+]|[^\s>+]+)/g;
  let match;
  let child = false;
  while ((match = re.exec(selector))) {
    const token = match[1];
    if (token === ":scope") {
      child = false;
      continue;
    }
    if (token === ">") {
      child = true;
      continue;
    }
    tokens.push({ sel: token, child });
    child = false;
  }
  return tokens;
}

function matchSimple(node, simple) {
  if (!node || !node.tagName || node.tagName === "#DOCUMENT") return false;
  let body = simple.trim();
  if (body === "*") return true;
  const attrs = [];
  body = body.replace(/\[([^\]=\s]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\]]+)))?\]/g, (_, name, quoted, apos, bare) => {
    attrs.push([name.toLowerCase(), quoted ?? apos ?? (bare === undefined ? null : bare)]);
    return "";
  });
  const classes = [];
  body = body.replace(/\.([A-Za-z0-9_-]+)/g, (_, cls) => {
    classes.push(cls);
    return "";
  });
  let id = null;
  body = body.replace(/#([A-Za-z0-9_-]+)/g, (_, value) => {
    id = value;
    return "";
  });
  body = body.trim();
  if (body && body.toUpperCase() !== node.tagName) return false;
  if (id !== null && (node.attrs.id || "") !== id) return false;
  const tokens = (node.attrs.class || "").split(/\s+/).filter(Boolean);
  if (classes.some((cls) => !tokens.includes(cls))) return false;
  for (const [name, value] of attrs) {
    if (node.attrs[name] === undefined) return false;
    if (value !== null && node.attrs[name] !== value) return false;
  }
  return true;
}

function observationsOf(html) {
  return measurePage(parseHtml(html), 1280).observations;
}

function warningsOf(html, width) {
  return measurePage(parseHtml(html), width || 1280).warnings;
}

function selfTest() {
  let failed = 0;
  const check = (condition, label) => {
    if (condition) console.log("PASS " + label);
    else {
      console.error("FAIL " + label);
      failed += 1;
    }
  };
  const clean = `<html data-path="/"><body>
    <header><a href="/leiligheter/">Leiligheter</a><a class="ds-button" href="/kontakt/">Kontakt</a></header>
    <main>
      <section data-tone="primary" data-surface="subtle"><h1>Bo ved fjorden</h1><p class="actions"><a class="ds-button" href="#enheter">Se enhetene</a></p></section>
      <section id="enheter" data-tone="neutral" data-surface="default"><h2>Tre leiligheter</h2>
        <div class="grid" data-columns="1fr 1fr 1fr"><img src="a.jpg" width="1600" height="1000"><img src="b.jpg" width="1600" height="1000"><img src="c.jpg" width="1600" height="1000"></div>
      </section>
      <section data-tone="support" data-surface="tinted"><h2>Midt i Balestrand</h2></section>
      <section data-tone="primary" data-surface="strong"><h2>Bestill</h2><p class="actions"><a class="ds-button" href="https://airbnb.example/stay">Sjekk ledige datoer</a></p></section>
    </main></body></html>`;
  const cleanReport = measurePage(parseHtml(clean), 1280);
  check(cleanReport.warnings.length === 0, "clean page warnings: " + cleanReport.warnings.join(" | "));
  check(cleanReport.surfaces.length === 4 && cleanReport.surfaces[0].tone === "primary" && cleanReport.surfaces[0].surface === "subtle", "surfaces record tone and surface");
  check(cleanReport.surfaces.every((item) => item.bg && item.fg) && new Set(cleanReport.surfaces.map((item) => item.bg)).size >= 3, "surfaces record bg and fg");

  const mixed = `<main><section data-tone="neutral" data-surface="default"><h2>Units</h2><div class="grid" data-columns="1fr 1fr"><img src="tall.jpg" width="800" height="1200"><img src="wide.jpg" width="1600" height="1000"></div></section></main>`;
  check(warningsOf(mixed).includes("Mixed card orientation: Units"), "mixed card orientation");
  const even = `<main><section><h2>Units</h2><div class="grid" data-columns="1fr 1fr"><img width="1600" height="1000"><img width="1200" height="900"></div></section></main>`;
  check(!warningsOf(even).some((warning) => warning.startsWith("Mixed card orientation")), "matching landscapes stay quiet");

  const duplicate = `<html data-path="/"><body><header><a class="ds-button" href="/leiligheter/#sammenlign">Se</a></header><main><section><h1>Home</h1><a class="ds-button" href="/leiligheter/#sammenlign">Se</a></section></main></body></html>`;
  check(observationsOf(duplicate).some((warning) => warning.startsWith("Circular or duplicate CTA")), "duplicate header CTA");
  const overview = `<html data-path="/"><body><header><a href="/leiligheter/">Leiligheter</a><a class="ds-button" href="/kontakt/">Kontakt</a></header><main><section><h1>Home</h1><p class="actions"><a class="ds-button" href="/leiligheter/#sammenlign">Sammenlign</a></p></section></main></body></html>`;
  check(observationsOf(overview).some((warning) => warning.includes("/leiligheter#sammenlign")), "overview anchor CTA");
  const samePage = `<html data-path="/"><body><header><a class="ds-button" href="/kontakt/">Kontakt</a></header><main><section><h1>Home</h1><a class="ds-button" href="#enheter">Se</a></section></main></body></html>`;
  check(!observationsOf(samePage).some((warning) => warning.startsWith("Circular or duplicate CTA")), "same-page anchor stays quiet");
  const detail = `<html data-path="/leiligheter/holmen-19-a"><body><header><a class="ds-button" href="/kontakt/">Kontakt</a></header><main><section><h1>19A</h1><a class="ds-button" href="/leiligheter/#sammenlign">Andre</a></section></main></body></html>`;
  check(!observationsOf(detail).some((warning) => warning.startsWith("Circular or duplicate CTA")), "detail-page overview link stays quiet");
  const contact = `<html data-path="/"><body><header><a class="ds-button" href="/booking">Bestill</a></header><main><section><h1>Home</h1><a class="ds-button" href="/kontakt/#skjema">Skriv</a></section></main></body></html>`;
  check(!observationsOf(contact).some((warning) => warning.startsWith("Circular or duplicate CTA")), "contact anchor stays quiet");

  const legacy = measurePage(parseHtml("<main><section data-tinted=\"true\" data-color=\"primary\"><h2>Old</h2></section><section data-dark=\"true\"><h2>Night</h2></section><section data-quiet=\"true\"><h2>Quiet</h2></section></main>"), 1280);
  check(legacy.surfaces.map((item) => item.surface).join(",") === "tinted,dark,subtle", "legacy tinted, dark and quiet");
  check(legacy.surfaces[0].tone === "primary", "legacy data-color tone");

  const shared = observationsOf('<main><section style="background-color: rgb(255, 255, 255)"><h2>One</h2></section><section style="background-color: rgb(255, 255, 255)"><h2>Two</h2></section></main>');
  check(shared.includes("Shared surface: Two"), "shared surface regression");
  const phone = `<main><section><h2 data-bottom="40">Vert</h2><img class="rounded-full" data-top="200" width="400" height="400" src="p.jpg"></section></main>`;
  check(warningsOf(phone, 390).includes("Portrait after copy: Vert"), "portrait after copy on a phone");
  check(!warningsOf(phone, 1280).includes("Portrait after copy: Vert"), "portrait check is quiet on desktop");
  return failed;
}

function runCli() {
  const fs = require("fs");
  const args = process.argv.slice(2);
  if (args[0] === "--self-test") process.exit(selfTest() ? 1 : 0);
  if (!args[0]) {
    console.error("Usage: node measure.js <fixture.html> [width] | node measure.js --self-test");
    process.exit(2);
  }
  const report = measurePage(parseHtml(fs.readFileSync(args[0], "utf8")), Number(args[1] || 1280));
  process.stdout.write(JSON.stringify(report, null, 2) + "\n");
}

if (typeof module !== "undefined" && module.exports) module.exports = { measurePage, parseHtml };
if (typeof require !== "undefined" && typeof module !== "undefined" && require.main === module) runCli();
