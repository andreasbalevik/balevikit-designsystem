// Browser stress test for the responsive task-links variant. Builds a temporary
// Hugo content directory so the fixtures never become example-site content.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const os = require('node:os');
const path = require('node:path');
const {execFileSync} = require('node:child_process');

const site = path.resolve(__dirname, '..');
let puppeteer;
try { puppeteer = require('puppeteer-core'); }
catch (error) {
  if (!process.env.PUPPETEER_CORE_PATH) {
    throw new Error('Install puppeteer-core or set PUPPETEER_CORE_PATH to the installed package directory.');
  }
  puppeteer = require(process.env.PUPPETEER_CORE_PATH);
}
const chrome = process.env.CHROMIUM_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
assert(fs.existsSync(chrome), `Chromium not found: ${chrome}`);

const counts = [2, 4, 7];
const widths = [320, 390, 639, 640, 767, 768, 1024, 1440];
const label = 'Veiledning om dokumentasjon for reparasjon av elektriske transportsykler og tilhørende komponenter';
const description = 'Ta med kvittering, modellnummer og en detaljert beskrivelse av feilen når du ber om hjelp.';

function quote(value) { return JSON.stringify(value); }

function makeFixture() {
  const sections = counts.map(count => {
    const items = Array.from({length: count}, (_, i) => [
      `      - title: ${quote(`${label} – valg ${i + 1}`)}`,
      `        description: ${quote(`${description} Referanse ${i + 1}.`)}`,
      `        url: ${quote(`/task-counts/${count}/${i + 1}/`)}`,
    ].join('\n')).join('\n');
    return [
      `  - pattern: oppgaver`,
      `    id: task-counts-${count}`,
      `    title: ${quote(`${count} lange oppgaver`)}`,
      `    variant: responsive`,
      `    items:`,
      items,
    ].join('\n');
  }).join('\n');

  return [
    '---',
    'title: Temporary responsive task fixture',
    'description: Temporary content for the task layout browser check.',
    'layout: landing',
    'sections:',
    sections,
    '---',
    '',
  ].join('\n');
}

function mime(file) {
  return ({
    '.css': 'text/css', '.html': 'text/html', '.js': 'text/javascript',
    '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.png': 'image/png',
  })[path.extname(file)] || 'application/octet-stream';
}

function serve(root) {
  const server = http.createServer((req, res) => {
    let pathname;
    try { pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname); }
    catch { res.writeHead(400).end(); return; }
    let target = path.resolve(root, `.${pathname}`);
    if (!target.startsWith(root + path.sep) && target !== root) { res.writeHead(403).end(); return; }
    if (fs.existsSync(target) && fs.statSync(target).isDirectory()) target = path.join(target, 'index.html');
    if (!fs.existsSync(target) || !fs.statSync(target).isFile()) { res.writeHead(404).end(); return; }
    res.writeHead(200, {'content-type': mime(target)});
    fs.createReadStream(target).pipe(res);
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

async function inspect(page, count, width, textScale) {
  await page.setViewport({width, height: 900, deviceScaleFactor: 1});
  await page.goto(`http://127.0.0.1:${page.__port}/task-counts/`, {waitUntil: 'networkidle2'});
  await page.evaluate(scale => {
    document.documentElement.style.fontSize = scale === 200 ? '200%' : '';
  }, textScale);
  await page.evaluate(() => document.fonts.ready);

  const metrics = await page.$eval(`#task-counts-${count}`, section => {
    const list = section.querySelector('ul');
    const items = [...list.children];
    const positions = items.map(item => Math.round(item.getBoundingClientRect().left));
    const rowHeights = new Map();
    for (const item of items) {
      const key = Math.round(item.getBoundingClientRect().top);
      const heights = rowHeights.get(key) || [];
      heights.push(item.getBoundingClientRect().height);
      rowHeights.set(key, heights);
    }
    const rowUneven = [...rowHeights.values()].some(heights => Math.max(...heights) - Math.min(...heights) > 1);
    const open = section.querySelector('.bv-task-open');
    const overflowing = [...section.querySelectorAll('li, h3, p')]
      .filter(el => el.clientWidth && el.scrollWidth > el.clientWidth + 1)
      .map(el => `${el.tagName}.${el.className || ''}`);
    const firstBorder = getComputedStyle(items[0]).borderBottomWidth;
    return {
      columns: new Set(positions).size,
      rows: rowHeights.size,
      rowGap: getComputedStyle(list).rowGap,
      border: firstBorder,
      itemPadding: getComputedStyle(open).paddingBlockStart,
      rowUneven,
      overflowing,
      docWidth: document.documentElement.scrollWidth,
    };
  });

  const expectedColumns = width < 640 ? 1 : 2;
  assert.equal(metrics.columns, expectedColumns, `${count} items at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.docWidth <= width, true, `page overflow at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.overflowing.length, 0, `text overflow at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.rowUneven, false, `uneven equal-group rows at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.border, width < 640 ? '1px' : '0px', `divider breakpoint for ${count} items at ${width}px: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.rowGap, width < 640 ? '0px' : (textScale === 200 ? '32px' : '16px'), `group gap at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  assert.equal(metrics.itemPadding, width < 640 ? (textScale === 200 ? '24px' : '12px') : (textScale === 200 ? '32px' : '16px'), `row padding at ${width}px / ${textScale}%: ${JSON.stringify(metrics)}`);
  return metrics;
}

(async () => {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'balevik-task-counts-'));
  const content = path.join(temp, 'content');
  const output = path.join(temp, 'public');
  const statsPath = path.join(site, 'hugo_stats.json');
  const originalStats = fs.existsSync(statsPath) ? fs.readFileSync(statsPath) : null;
  fs.mkdirSync(content);
  fs.writeFileSync(path.join(content, 'task-counts.md'), makeFixture());
  let server;
  let browser;
  try {
    execFileSync('npm', ['run', 'build', '--', '--contentDir', content, '--destination', output], {cwd: site, stdio: 'inherit'});
    server = await serve(output);
    const port = server.address().port;
    browser = await puppeteer.launch({executablePath: chrome, args: ['--disable-dev-shm-usage']});
    const page = await browser.newPage();
    page.__port = port;

    for (const count of counts) {
      for (const width of widths) {
        const normal = await inspect(page, count, width, 100);
        const enlarged = await inspect(page, count, width, 200);
        console.log(`${count} items ${width}px: ${normal.columns} columns; 200% text ${enlarged.columns} columns; ${enlarged.rows} rows, no overflow`);
      }
    }
  } finally {
    if (browser) await browser.close();
    if (server) await new Promise(resolve => server.close(resolve));
    if (originalStats === null) fs.rmSync(statsPath, {force: true});
    else fs.writeFileSync(statsPath, originalStats);
    fs.rmSync(temp, {recursive: true, force: true});
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
