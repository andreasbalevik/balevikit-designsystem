const {spawn} = require('node:child_process');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');

const site = path.resolve(__dirname, '..');
const repo = path.resolve(site, '..');
const publicDir = path.join(site, 'public');
const puppeteerModules = process.env.NODE_PATH || path.join(repo, 'exampleSite/node_modules');
const chromium = process.env.CHROMIUM_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

if (!fs.existsSync(publicDir)) throw new Error(`Build exampleSite first; missing ${publicDir}`);
if (!fs.existsSync(path.join(puppeteerModules, 'puppeteer-core'))) {
  throw new Error(`Missing puppeteer-core in ${puppeteerModules}`);
}

const env = {
  ...process.env,
  CHROMIUM_PATH: chromium,
  NODE_PATH: [puppeteerModules, process.env.NODE_PATH].filter(Boolean).join(path.delimiter),
};

const types = {
  '.css': 'text/css; charset=utf-8',
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ico': 'image/x-icon',
};

function createStaticServer() {
  return http.createServer((request, response) => {
    if (request.method !== 'GET' && request.method !== 'HEAD') {
      response.writeHead(405, {allow: 'GET, HEAD'}).end();
      return;
    }

    let pathname;
    try { pathname = decodeURIComponent(new URL(request.url, 'http://127.0.0.1').pathname); }
    catch { response.writeHead(400).end(); return; }

    let file = path.resolve(publicDir, `.${pathname}`);
    if (file !== publicDir && !file.startsWith(publicDir + path.sep)) {
      response.writeHead(403).end();
      return;
    }
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, 'index.html');
    if (!fs.existsSync(file) || !fs.statSync(file).isFile()) {
      response.writeHead(404).end();
      return;
    }

    response.writeHead(200, {'content-type': types[path.extname(file).toLowerCase()] || 'application/octet-stream'});
    if (request.method === 'HEAD') response.end();
    else fs.createReadStream(file).pipe(response);
  });
}

function listen(server) {
  return new Promise((resolve, reject) => {
    const fail = error => { server.close(); reject(error); };
    server.once('error', fail);
    server.listen(0, '127.0.0.1', () => {
      server.removeListener('error', fail);
      resolve(server.address().port);
    });
  });
}

function run(script, args = []) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [path.join(__dirname, script), ...args], {
      cwd: site,
      env,
      stdio: 'inherit',
    });
    child.once('error', reject);
    child.once('exit', (code, signal) => {
      if (code === 0) resolve();
      else reject(new Error(`${script} exited ${signal ? `on ${signal}` : `with status ${code}`}`));
    });
  });
}

function close(server) {
  if (!server?.listening) return Promise.resolve();
  server.closeAllConnections?.();
  return new Promise((resolve, reject) => {
    server.close(error => error ? reject(error) : resolve());
  });
}

(async () => {
  const server = createStaticServer();
  try {
    const port = await listen(server);
    const baseURL = `http://127.0.0.1:${port}/`;
    console.log(`Serving ${publicDir} at ${baseURL}`);
    await run('journey.cjs', [baseURL]);
    await run('task_counts.cjs');
  } finally {
    await close(server);
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
