#!/usr/bin/env node
"use strict";

const { spawnSync } = require("child_process");
const path = require("path");

const root = path.resolve(__dirname, "..");
const measure = path.join(root, "scripts/measure.js");
const fixture = path.join(root, "tests/fixtures/balevikit/home.html");

function run(args) {
  return spawnSync(process.execPath, [measure, ...args], { encoding: "utf8" });
}

let failed = 0;
function expect(condition, label) {
  console.log((condition ? "PASS " : "FAIL ") + label);
  if (!condition) failed += 1;
}

const self = run(["--self-test"]);
expect(self.status === 0, "measure.js --self-test exits 0");
if (self.status !== 0) process.stderr.write(self.stdout + self.stderr);

// A browser URL is authoritative even when markup contains a stale fixture path.
const { measurePage, parseHtml } = require(measure);
global.location = { pathname: "/actual/" };
const browserRoute = measurePage(parseHtml('<html data-path="/stale/"><main></main></html>'), 390);
expect(browserRoute.route === "/actual/", "browser location takes precedence over data-path");
delete global.location;

const page = run([fixture, "1280"]);
expect(page.status === 0, "measure.js fixture exits 0");
let report = {};
try {
  report = JSON.parse(page.stdout);
} catch (error) {
  expect(false, "fixture JSON parses");
}
expect(Array.isArray(report.warnings) && report.warnings.length === 0, "fixture has no warnings: " + (report.warnings || []).join(" | "));
expect(Array.isArray(report.surfaces) && report.surfaces.length === 4, "fixture records four surfaces");
const fields = (report.surfaces || []).every((item) => item.tone && item.surface && item.bg && item.fg);
expect(fields, "fixture surfaces include tone, surface, bg and fg");
expect(typeof report.route === "string" && "hero" in report, "fixture includes route and hero");

if (failed) {
  console.log(failed + " check(s) failed");
  process.exit(1);
}
console.log("All measure checks passed");
