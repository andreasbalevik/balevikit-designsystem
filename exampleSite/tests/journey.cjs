// Optional browser test. See README for local Chromium and puppeteer-core setup.
const assert = require('node:assert/strict');
const puppeteer = require('puppeteer-core');
const base = new URL(process.argv[2] || 'http://127.0.0.1:1313/');
assert(['127.0.0.1', 'localhost'].includes(base.hostname), 'Use a local example build');

async function visit(page, route) {
  const response = await page.goto(new URL(route, base).href);
  assert(response.ok() || response.status() === 304, route);
  await page.evaluate(() => document.fonts.ready);
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), route);
}

async function tabTo(page, selector) {
  for (let i = 0; i < 100; i++) {
    await page.keyboard.press('Tab');
    if (await page.evaluate(s => document.activeElement.matches(s), selector)) return;
  }
  assert.fail('Tab could not reach ' + selector);
}

async function measure(page, selector) {
  return page.$eval(selector, section => {
    function luminance(color) {
      const rgb = color.match(/[0-9.]+/g).slice(0, 3).map(n => Number(n) / 255)
        .map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4);
      return .2126 * rgb[0] + .7152 * rgb[1] + .0722 * rgb[2];
    }
    const links = [...section.querySelectorAll('a')];
    const ratios = [...section.querySelectorAll('a, p, label, button, time')].filter(el => el.getClientRects().length).map(el => {
      let bg = el;
      while (bg && getComputedStyle(bg).backgroundColor === 'rgba(0, 0, 0, 0)') bg = bg.parentElement;
      if (!bg) throw new Error('No opaque background found');
      const a = luminance(getComputedStyle(el).color);
      const b = luminance(getComputedStyle(bg).backgroundColor);
      return (Math.max(a,b) + .05) / (Math.min(a,b) + .05);
    });
    const list = section.querySelector('ul');
    if (!list) return {contrast: Math.min(...ratios)};
    return {
      links: links.map(a => a.getAttribute('href')),
      height: list.offsetHeight,
      columns: new Set([...list.children].map(li => li.offsetLeft)).size,
      contrast: +Math.min(...ratios).toFixed(2)
    };
  });
}

async function compareCalendar(page, width) {
  await visit(page, '/fotoguide/');
  const photos = await page.$$eval('main img', async images => {
    await Promise.all(images.map(img => { img.loading = 'eager'; return img.decode(); }));
    return images.map(img => [img.clientWidth, img.clientHeight, img.naturalWidth]);
  });
  assert.equal(photos.length, 7);
  assert.deepEqual(photos[1].slice(0,2), [80, 120], 'Portrait example should retain its 2/3 composition');
  assert.deepEqual(photos[2].slice(0,2), [80, 80], 'Default secondary image remains square');
  assert(photos.every(([w,h,n]) => w > 0 && h > 0 && n > 0));
  if (process.env.CAPTURE_DIR && [390,768,1024].includes(width)) {
    await (await page.$('#start')).screenshot({path: process.env.CAPTURE_DIR + '/lead-' + width + '.png'});
  }
  await visit(page, '/patterns/kalender/');
  await tabTo(page, '.pd-preview summary');
  await page.keyboard.press('Enter');
  await page.waitForSelector('#turer-kort a', {visible: true, timeout:3000});
  // Chrome can report a link box before the opening disclosure accepts Tab.
  await page.waitForFunction(() => {
    const details = document.querySelector('.pd-preview details[open]');
    const section = document.querySelector('#turer-kort');
    return details && details.getBoundingClientRect().bottom >= section.getBoundingClientRect().bottom - 1;
  }, {timeout: 3000});
  const rows = await measure(page, '#turer');
  const cards = await measure(page, '#turer-kort');
  assert.deepEqual(cards.links, rows.links);
  assert(cards.contrast >= 4.5 && rows.contrast >= 4.5, JSON.stringify({cards,rows}));
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
  const events = await page.$$eval('.pd-preview section', sections => sections.map(section =>
    [...section.querySelectorAll('li')].map(li => ({
      title: li.querySelector('a').textContent.trim(),
      date: li.querySelector('time').dateTime,
      timeAndPlace: li.querySelector('time + span, h3 + p')?.textContent.trim()
    }))));
  assert(events[0].every(e => e.timeAndPlace?.startsWith('Kl.')));
  assert.deepEqual(events[0], events[1]);
  if (process.env.CAPTURE_DIR) {
    await (await page.$('#turer-kort')).screenshot({path: process.env.CAPTURE_DIR + '/events-' + width + '.png'});
  }
  for (const link of cards.links) {
    await page.keyboard.press('Tab');
    assert.equal(await page.evaluate(() => document.activeElement.getAttribute('href')), link);
  }
  console.log(width, 'events (rows/cards)', rows.height, cards.height, 'contrast', cards.contrast);
}

async function run(browser) {
  const page = await browser.newPage();
  await page.emulateMediaFeatures([{name:'prefers-reduced-motion', value:'reduce'}]);
  for (const width of [320, 390, 640, 767, 768, 1024, 1440]) {
    await page.setViewport({width, height: 900});
    await compareCalendar(page, width);
    await visit(page, '/patterns/oppgaver/');
    await tabTo(page, '.pd-preview summary');
    await page.keyboard.press('Enter');
    await page.waitForSelector('#sykkelhjelp-responsive a', {visible: true});
    await page.$$eval('.pd-preview details', all => all.forEach(d => d.open = true));
    const results = {};
    for (const variant of ['open','rows','responsive']) {
      const m = await measure(page, '#sykkelhjelp-' + variant);
      assert(m.contrast >= 4.5, JSON.stringify(m));
      results[variant] = m;
      assert.deepEqual(m.links, results.open.links);
    }
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    await visit(page, '/landingsside/');
    const full = await measure(page, '#finn-hjelp');
    assert.equal(full.columns, width < 768 ? 1 : 3);
    assert(full.contrast >= 4.5);
    assert.deepEqual(full.links, results.open.links);
    console.log(width, 'catalogue heights (open/rows/responsive)', ...Object.values(results).map(m => m.height),
      'full columns, min contrast', full.columns, full.contrast);
    if (process.env.CAPTURE_DIR) {
      await page.screenshot({path: process.env.CAPTURE_DIR + '/tasks-' + width + '.png'});
    }
    const stress = await page.$eval('#finn-hjelp', section => {
      const a = section.querySelector('a');
      const original = a.textContent;
      a.textContent = 'Vedlikeholdsavtale for elektriske transportsykler';
      const fits = document.documentElement.scrollWidth <= innerWidth &&
        [...section.querySelectorAll('li')].every(li => li.scrollWidth <= li.clientWidth + 1);
      a.textContent = original;
      return fits;
    });
    assert(stress, 'Long label overflow at ' + width);
    await tabTo(page, '#finn-hjelp a');
    for (const href of full.links) {
      assert.equal(await page.evaluate(() => document.activeElement.getAttribute('href')), href);
      if (href !== full.links.at(-1)) await page.keyboard.press('Tab');
    }
    assert(await page.evaluate(() => {
      const style = getComputedStyle(document.activeElement);
      return style.outlineStyle !== 'none' || style.boxShadow !== 'none';
    }), 'Missing keyboard focus');
    await Promise.all([page.waitForNavigation(), page.keyboard.press('Enter')]);
    assert.equal(page.url(), new URL('/sykkelverksted/#elsykkel', base).href);
    assert(await page.$eval(':target', el => el.innerText.includes('Feil på elsykkelen')));
    await page.waitForSelector("#elsykkel:focus", {timeout:3000});
    await page.keyboard.press('Tab');
    assert(await page.evaluate(() => document.activeElement.matches('#elsykkel a')), 'Next focus should offer elsykkel contact');
    await Promise.all([page.waitForNavigation(), page.keyboard.press('Enter')]);
    assert.equal(page.url(), new URL('/sykkelverksted/kontakt/elsykkel/', base).href);
    assert(await page.$eval('h1', h => h.innerText.includes('elsykkel')));
    assert((await measure(page, 'main')).contrast >= 4.5, 'Contact contrast');
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    if (process.env.CAPTURE_DIR) {
      await page.screenshot({path: process.env.CAPTURE_DIR + '/contact-' + width + '.png'});
    }
    await tabTo(page, '[data-contact-email] input[name=name]');
    await page.keyboard.type('Test');
    await page.keyboard.press('Tab');
    await page.keyboard.type('test@example.invalid');
    await page.keyboard.press('Tab');
    await page.keyboard.type('Motoren stopper.');
    await page.keyboard.press('Tab');
    await page.keyboard.press('Enter');
    const draft = new URL(await page.$eval('[data-contact-draft]', a => a.href));
    assert.equal(draft.protocol, 'mailto:');
    assert.equal(draft.searchParams.get('subject'), 'Sykkelverksted – Elsykkel');
    assert(draft.searchParams.get('body').includes('Motoren stopper.'));
  }
  const topics = {gjennomgang: 'Ettersyn', reparasjon: 'Reparasjon', elsykkel: 'Elsykkel'};
  for (const [id, topic] of Object.entries(topics)) {
    const route = '/sykkelverksted/kontakt/' + id + '/';
    await visit(page, '/sykkelverksted/#' + id);
    const action = await page.$eval(':target a', a => [a.pathname, a.innerText]);
    assert.equal(action[0], route);
    await visit(page, route);
    assert.equal(await page.$eval('h1', h => h.innerText), action[1]);
    assert.equal(await page.$eval('[data-contact-email]', f => f.dataset.subject), 'Sykkelverksted – ' + topic);
  }
  await visit(page, '/sykkelverksted/#verkstedkontakt');
  assert.equal(await page.$eval(':target form', f => f.dataset.subject), 'Sykkelverksted');
  for (const mode of ['disabled','blocked']) {
    const fallback = await browser.newPage();
    await fallback.setViewport({width: mode === 'disabled' ? 390 : 1440, height: 900});
    if (mode === 'disabled') await fallback.setJavaScriptEnabled(false);
    else {
      await fallback.setRequestInterception(true);
      fallback.on('request', r => r.resourceType() === 'script' ? r.abort() : r.continue());
    }
    await visit(fallback, '/industri/#kontakt');
    await fallback.waitForSelector('[data-contact-fallback] a', {visible:true, timeout:3000});
    const target = new URL(await fallback.$eval('[data-contact-fallback] a', a => a.href));
    assert.equal(target.searchParams.get('subject'), 'Forespørsel om reservedeler');
    for (const [id, topic] of Object.entries(topics)) {
      await visit(fallback, '/sykkelverksted/kontakt/' + id + '/');
      const href = await fallback.$eval('[data-contact-fallback] a', a => a.href);
      assert.equal(new URL(href).searchParams.get('subject'), 'Sykkelverksted – ' + topic);
    }
    console.log(mode, 'fallback OK');
    await fallback.close();
  }
}

(async () => {
  const browser = await puppeteer.launch({executablePath: process.env.CHROMIUM_PATH});
  try { await run(browser); } finally { await browser.close(); }
})().catch(error => {console.error(error); process.exitCode = 1;});
