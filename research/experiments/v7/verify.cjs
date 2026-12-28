const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { createRequire } = require('node:module');

const root = path.resolve(__dirname, '../..');
const output = path.join(__dirname, 'public');
const evidence = path.join(output, 'screenshots');
const sizes = [[390, 844], [895, 900], [1440, 900]];
const drafts = { 'jostedal-a': 1321, 'jostedal-b': 1322, royrvik: 1323 };
const originals = {
  'jostedal-baseline': [1324, 'hugo-jostedal-industrier.no'],
  'royrvik-baseline': [1325, 'hugo-royrvik-bygg-og-betong'],
};
const origin = port => `http://127.0.0.1:${port}`;
const mime = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2', '.woff': 'font/woff', '.json': 'application/json',
};

function serve(directory, port) {
  const server = http.createServer((request, response) => {
    try {
      const url = new URL(request.url, origin(port));
      let file = path.resolve(directory, '.' + decodeURIComponent(url.pathname));
      if (file !== directory && !file.startsWith(directory + path.sep)) throw new Error('Outside preview');
      if (fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
      if (!['GET', 'HEAD'].includes(request.method)) {
        response.writeHead(405).end();
        return;
      }
      response.writeHead(200, { 'Content-Type': mime[path.extname(file)] || 'application/octet-stream' });
      if (request.method === 'HEAD') response.end();
      else fs.createReadStream(file).on('error', () => response.end()).pipe(response);
    } catch {
      response.writeHead(404).end();
    }
  });
  return new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(port, '127.0.0.1', () => resolve(server));
  });
}

async function open(page, url) {
  if (page.url().split('#')[0] === url.split('#')[0]) await page.goto('about:blank');
  const response = await page.goto(url, { waitUntil: 'domcontentloaded' });
  assert.equal(response.status(), 200, url);
  await page.waitForSelector('main h1', { visible: true });
}

async function followMenu(page, base, destination) {
  await open(page, base + '/');
  const toggle = 'button[aria-controls="navbar-sticky"]';
  if (await page.$eval(toggle, element => element.getClientRects().length > 0)) {
    await page.click(toggle);
    await page.waitForFunction(selector => document.querySelector(selector).getAttribute('aria-expanded') === 'true', {}, toggle);
  }
  await follow(page, `#navbar-sticky a[href="${destination}"]`);
}

async function follow(page, selector, keyboard = false) {
  const link = await page.waitForSelector(selector, { visible: true });
  const href = await link.evaluate(element => element.href);
  const before = new URL(page.url());
  const target = new URL(href);
  const samePage = before.pathname === target.pathname && before.search === target.search;
  const completed = samePage
    ? page.waitForFunction(url => location.href === url, {}, href)
    : page.waitForNavigation({ waitUntil: 'domcontentloaded' });
  if (keyboard) {
    let focused = false;
    for (let index = 0; index < 90 && !focused; index += 1) {
      await page.keyboard.press('Tab');
      focused = await link.evaluate(element => element === document.activeElement);
    }
    assert.ok(focused, `Link cannot be reached by Tab: ${selector}`);
    await page.keyboard.press('Enter');
  } else {
    await link.click();
  }
  await completed;
  assert.equal(page.url(), href);
  return { from: before.pathname, to: target.pathname + target.hash, type: samePage ? 'anchor' : 'page' };
}

async function inspect(page, width, measurement, name) {
  await page.evaluate(async () => {
    for (const image of document.images) image.loading = 'eager';
    await Promise.all([...document.images].map(image => image.decode().catch(() => {})));
    await document.fonts.ready;
  });
  await page.addScriptTag({ content: measurement });
  const result = await page.evaluate(width => {
    const measured = measurePage(document, width);
    const srgb = value => value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4;
    const rgb = value => (value.match(/[\d.]+/g) || []).map(Number);
    const light = color => rgb(color).slice(0, 3).map(v => srgb(v / 255))
      .reduce((total, v, index) => total + v * [0.2126, 0.7152, 0.0722][index], 0);
    const contrasts = [...document.querySelectorAll('main h1, main h2, main p, main a, main button')].flatMap(element => {
      if (!element.getClientRects().length || !element.innerText.trim()) return [];
      let background = element;
      while (background && ['rgba(0, 0, 0, 0)', 'transparent'].includes(getComputedStyle(background).backgroundColor)) {
        background = background.parentElement;
      }
      if (!background || getComputedStyle(background).backgroundImage !== 'none') return [];
      const fg = getComputedStyle(element);
      const a = light(fg.color);
      const b = light(getComputedStyle(background).backgroundColor);
      const ratio = (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
      const large = parseFloat(fg.fontSize) >= 24 || (parseFloat(fg.fontSize) >= 18.67 && Number(fg.fontWeight) >= 700);
      return ratio < (large ? 3 : 4.5) ? [{ text: element.innerText.slice(0, 80), ratio: +ratio.toFixed(2) }] : [];
    });
    return { ...measured, heading: document.querySelector('main h1').innerText.trim(), contrasts };
  }, width);
  if (!name?.includes('baseline')) {
    assert.equal(result.overflow, 0, `${page.url()} at ${width}px`);
    assert.deepEqual(result.broken, [], `${page.url()} at ${width}px`);
  }
  if (name && width !== 895) {
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: path.join(evidence, `${name}-${width}.jpg`), fullPage: true, quality: 83 });
  }
  return result;
}

async function checkEnquiry(page, model) {
  assert.match(await page.$eval('main h1', heading => heading.innerText), new RegExp(model, 'i'));
  const form = 'form[data-contact-email]';
  await page.waitForSelector(form, { visible: true });
  await page.type(`${form} [name="name"]`, 'Pilotbrukar');
  await page.type(`${form} [name="email"]`, 'pilot@example.test');
  await page.type(`${form} [name="message"]`, 'Lokalt utkast for piloten.');
  await page.click(`${form} button[type="submit"]`);
  const draft = await page.$eval(`${form} [data-contact-draft]`, link => link.href);
  const subject = new URL(draft).searchParams.get('subject');
  assert.match(subject, new RegExp(model, 'i'));
  return subject;
}

async function verifyJostedal(page, name, base, width, measurement) {
  const model = '/produkta-vare/operasjonsbord/ji-5200/';
  const contact = '/kontakt/operasjonsbord-ji-5200/';
  const isA = name === 'jostedal-a';
  const keyboard = width === 895;
  await open(page, base + '/');
  const views = [await inspect(page, width, measurement, `${name}-heim`)];
  const steps = [];
  if (isA) {
    steps.push(await follow(page, 'main a[href="#produkta"]', keyboard));
    steps.push(await follow(page, 'main #produkta a[href="/produkta-vare/operasjonsbord/"]', keyboard));
  } else {
    steps.push(await follow(page, 'main a[href="/produkta-vare/"]', keyboard));
  }
  views.push(await inspect(page, width, measurement, `${name}-val`));
  steps.push(await follow(page, `main a[href="${model}"]`, keyboard));
  views.push(await inspect(page, width, measurement, `${name}-modell`));
  steps.push(await follow(page, `main a[href="${contact}"]`, keyboard));
  views.push(await inspect(page, width, measurement, `${name}-kontakt`));
  const subject = await checkEnquiry(page, 'JI-5200');

  await open(page, base + model);
  assert.ok(await page.$(`main a[href="${contact}"]`), 'Model has no direct contact entry');
  await open(page, base + contact);
  assert.match(await page.$eval('main h1', heading => heading.innerText), /JI-5200/);
  const extra = '/produkta-vare/undersokingsbenkar/ji-135/';
  await open(page, base + (isA ? '/produkta-vare/undersokingsbenkar/' : '/produkta-vare/#undersokingsbenkar'));
  await follow(page, `main a[href="${extra}"]`);
  await follow(page, 'main a[href="/kontakt/undersokingsbenkar-ji-135/"]');
  assert.match(await page.$eval('main h1', heading => heading.innerText), /JI-135/);
  await open(page, base + '/en/products/operating-tables/ji-5200/');
  await follow(page, 'main a[href="/en/contact/operating-tables-ji-5200/"]');
  assert.match(await page.$eval('main h1', heading => heading.innerText), /Enquire about JI-5200/);
  await followMenu(page, base, '/produkta-vare/');
  return { steps, views, subject };
}

async function verifyRoyrvik(page, base, width, measurement) {
  const keyboard = width === 895;
  await open(page, base + '/');
  const views = [await inspect(page, width, measurement, 'royrvik-heim')];
  const steps = [await follow(page, 'main a[href="#tenester"]', keyboard)];
  steps.push(await follow(page, 'main a[href="/tenester/#betongarbeid"]', keyboard));
  views.push(await inspect(page, width, measurement, 'royrvik-tenester'));
  assert.match(await page.$eval('#betongarbeid', element => element.innerText), /Grunnmur, plate på mark/);
  steps.push(await follow(page, 'main #betongarbeid a[href="/kontakt/betongarbeid/"]', keyboard));
  views.push(await inspect(page, width, measurement, 'royrvik-kontakt'));
  assert.match(await page.$eval('main h1', heading => heading.innerText), /betongarbeid/i);
  assert.ok(await page.$('main a[href="tel:+4757696560"]'));

  await open(page, base + '/tenester/#betongarbeid');
  assert.ok(await page.$('#betongarbeid a[href="/kontakt/betongarbeid/"]'));
  await open(page, base + '/tenester/#nybygg');
  await follow(page, 'main #nybygg a[href="/kontakt/nybygg/"]');
  assert.match(await page.$eval('main h1', heading => heading.innerText), /nybygg/i);
  await open(page, base + '/kontakt/betongarbeid/');
  assert.match(await page.$eval('main h1', heading => heading.innerText), /betongarbeid/i);
  await followMenu(page, base, '/tenester/');
  return { steps, views };
}

async function verifyBaseline(page, name, base, width, measurement) {
  await open(page, base + '/');
  const views = [await inspect(page, width, measurement, `${name}-heim`)];
  if (name === 'jostedal-baseline') {
    const categories = () => [...document.querySelectorAll('main section#produkta a[href], main section#kategoriar a[href]')]
      .map(link => new URL(link.href).pathname).filter(url => url !== '/produkta-vare/');
    const home = await page.evaluate(categories);
    const steps = [await follow(page, 'main a[href="/produkta-vare/"]')];
    const overview = await page.evaluate(categories);
    assert.equal(new Set(home.filter(link => overview.includes(link))).size, 6);
    views.push(await inspect(page, width, measurement, `${name}-oversikt`));
    steps.push(await follow(page, 'main a[href="/produkta-vare/operasjonsbord/"]'));
    steps.push(await follow(page, 'main a[href="/produkta-vare/operasjonsbord/ji-5200/"]'));
    steps.push(await follow(page, 'main a[href="/kontakt/"]'));
    const heading = await page.$eval('main h1', element => element.innerText);
    assert.doesNotMatch(heading, /JI-5200/);
    return { steps, views, repeatedCategories: 6, heading };
  }
  const links = await page.$$eval('main #tenester a', items => items.map(item => item.pathname + item.hash));
  assert.deepEqual(links, ['/tenester/', '/tenester/', '/tenester/']);
  await open(page, base + '/tenester/');
  views.push(await inspect(page, width, measurement, `${name}-tenester`));
  return { views, linkedServices: links };
}

async function main() {
  const serving = process.argv.includes('--serve');
  const requested = process.argv.slice(2).filter(arg => arg !== '--serve');
  assert.ok(requested.every(name => Object.hasOwn(drafts, name)), `Unknown pilot: ${requested.join(' ')}`);
  const selection = Object.fromEntries(Object.entries(drafts).filter(([name]) => !requested.length || requested.includes(name)));
  const activeOriginals = Object.fromEntries(Object.entries(originals).filter(([name]) =>
    Object.keys(selection).some(draft => draft.startsWith(name.split('-')[0]))));
  const servers = [];
  let browser;
  try {
    for (const [name, port] of Object.entries(selection)) servers.push(await serve(path.join(output, name), port));
    if (serving) {
      for (const [name, port] of Object.entries(selection)) console.log(`${name} ${origin(port)}`);
      await new Promise(resolve => { process.once('SIGINT', resolve); process.once('SIGTERM', resolve); });
      return;
    }
    for (const [port, name] of Object.values(activeOriginals)) {
      servers.push(await serve(path.join(root, '../..', name, 'public'), port));
    }
    const puppeteer = createRequire(path.join(root, 'scripts/screenshots/capture.mjs'))('puppeteer-core');
    const skill = path.join(root, '../.agents/skills/p-balevikit');
    const measurement = fs.readFileSync(path.join(skill, 'scripts/measure.js'), 'utf8');
    const chrome = process.env.CHROMIUM_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
    browser = await puppeteer.launch({ executablePath: chrome, args: ['--hide-scrollbars'] });
    fs.mkdirSync(evidence, { recursive: true });
    const results = [];
    const targets = { ...Object.fromEntries(Object.entries(activeOriginals).map(([name, [port]]) => [name, port])), ...selection };
    for (const [name, port] of Object.entries(targets)) {
      for (const [width, height] of sizes) {
        const context = await browser.createBrowserContext();
        try {
          const page = await context.newPage();
          await page.setViewport({ width, height });
          await page.setRequestInterception(true);
          page.on('request', request => request.url().startsWith(origin(port) + '/') || request.url().startsWith('data:')
            ? request.continue() : request.abort());
          const base = origin(port);
          const result = name.includes('baseline') ? await verifyBaseline(page, name, base, width, measurement)
            : name === 'royrvik' ? await verifyRoyrvik(page, base, width, measurement)
            : await verifyJostedal(page, name, base, width, measurement);
          results.push({ name, width, ...result });
          fs.writeFileSync(path.join(output, 'checks.json'), JSON.stringify(results, null, 2));
          console.log(`${name} ${width}px OK`);
        } finally {
          await context.close();
        }
      }
    }
    for (const [name, port] of Object.entries(selection)) {
      const page = await browser.newPage();
      try {
        await page.setViewport({ width: 320, height: 844 });
        const paths = name === 'royrvik' ? ['/', '/tenester/#betongarbeid', '/kontakt/betongarbeid/']
          : ['/', name === 'jostedal-a' ? '/produkta-vare/operasjonsbord/' : '/produkta-vare/', '/produkta-vare/operasjonsbord/ji-5200/', '/kontakt/operasjonsbord-ji-5200/'];
        for (const route of paths) {
          await open(page, origin(port) + route);
          assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 320, `${name} ${route}`);
        }
        console.log(`${name} 320px OK`);
      } finally {
        await page.close();
      }
    }
  } finally {
    await browser?.close();
    for (const server of servers) server.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
