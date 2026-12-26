// HTML5 smoke test: serves a wasm-web bundle, runs it in headless Edge/Chrome with a mocked
// Yandex Games SDK (Playgama Bridge Yandex adapter), collects the console and takes screenshots
// over the DevTools protocol.
//
// usage: node tools/web_smoke.js <bundle_dir_with_index.html> <out_dir> [options]
//   --size=360x720     viewport (CSS px)        --secs=20       run time
//   --shots=3,8,15     screenshot times (s)      --autoplay=1    bot plays (cafe.autoplay)
//   --level=N          start level               --fresh=1       ignore the save (default 1)
//   --clicks=t:x:y,... taps in viewport px       --dpr=1         device pixel ratio
//   --coins=N          start with N coins (cafe.debug_coins)
//   --popup=win|jam|pause|decor|settings   open a popup at start (cafe.debug_popup)
//   --platform=yandex  Playgama platform_id (default yandex; use mock for the mock platform)
// Bundle first (from the project root):
//   java -cp <defold.jar> com.dynamo.bob.Bob --root . --platform wasm-web --architectures wasm-web
//        --variant debug --archive --bundle-output bundle/web build bundle
const fs = require('fs');
const path = require('path');
const http = require('http');
const { spawn, spawnSync } = require('child_process');

const [, , BUNDLE, OUT, ...rest] = process.argv;
const opt = { size: '360x720', secs: '20', shots: '3,8,15', autoplay: '1', level: '0', fresh: '1', clicks: '', dpr: '1', coins: '0', popup: '', lang: '', platform: 'yandex', unauthorized: '0', save: '' };
for (const a of rest) {
  const m = a.match(/^--(\w+)=(.*)$/);
  if (m) opt[m[1]] = m[2];
}
const [VW, VH] = opt.size.split('x').map(Number);
const CLICKS = opt.clicks.split(',').filter(Boolean).map(c => c.split(':').map(Number));
const PORT = 8700 + Math.floor(Math.random() * 200);
const DEBUG_PORT = 9300 + Math.floor(Math.random() * 200);
const edgeCoreDirs = fs.existsSync('C:/Program Files (x86)/Microsoft/EdgeCore')
  ? fs.readdirSync('C:/Program Files (x86)/Microsoft/EdgeCore').sort().reverse().map(d => path.join('C:/Program Files (x86)/Microsoft/EdgeCore', d, 'msedge.exe'))
  : [];
const BROWSER = [
  ...edgeCoreDirs,
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
].find(p => fs.existsSync(p));

fs.mkdirSync(OUT, { recursive: true });

// Mock of the Yandex Games SDK (/sdk.js) for the Playgama Bridge Yandex adapter.
// Logs lifecycle/ads/storage calls as [yandex] lines; serves cloud player data in memory.
const YANDEX_MOCK = `(function() {
  console.log('[yandex] sdk loaded');
  var authorized = __AUTH_INIT__;
  var playerData = __PLAYER_DATA__;
  var player = {
    getUniqueID: function() { return 'player-1'; },
    isAuthorized: function() { return authorized; },
    getName: function() { return authorized ? 'Tester' : ''; },
    getPhoto: function() { return ''; },
    getPayingStatus: function() { return 'none'; },
    getData: function(keys) {
      var out = {};
      if (keys) { keys.forEach(function(k) { if (k in playerData) out[k] = playerData[k]; }); }
      else { Object.keys(playerData).forEach(function(k) { out[k] = playerData[k]; }); }
      console.log('[yandex] getData', Object.keys(out).join(','));
      return Promise.resolve(out);
    },
    setData: function(data) {
      Object.keys(data).forEach(function(k) { playerData[k] = data[k]; });
      console.log('[yandex] setData', Object.keys(data).join(','));
      return Promise.resolve();
    },
  };
  var lbEntries = [
    { player: { uniqueID: 'player-2', publicName: 'Maria', getAvatarSrc: function() { return ''; } }, score: 15, rank: 1 },
    { player: { uniqueID: 'player-1', publicName: 'Tester', getAvatarSrc: function() { return ''; } }, score: 7, rank: 2 },
    { player: { uniqueID: 'player-3', publicName: 'Alex', getAvatarSrc: function() { return ''; } }, score: 5, rank: 3 },
    { player: { uniqueID: 'player-4', publicName: '', getAvatarSrc: function() { return ''; } }, score: 2, rank: 4 },
  ];
  var leaderboards = {
    setScore: function(name, score) {
      console.log('[yandex] leaderboard setScore', name, score);
      return Promise.resolve();
    },
    getEntries: function(name, opts) {
      console.log('[yandex] leaderboard getEntries', name, JSON.stringify(opts || {}));
      return Promise.resolve({ entries: lbEntries, userRank: authorized ? 2 : 0 });
    },
    setLeaderboardScore: function(name, score) {
      console.log('[yandex] leaderboard setScore', name, score);
      return Promise.resolve();
    },
    getLeaderboardEntries: function(name, opts) {
      console.log('[yandex] leaderboard getEntries', name, JSON.stringify(opts || {}));
      return Promise.resolve({ entries: lbEntries, userRank: authorized ? 2 : 0 });
    },
  };
  window.YaGames = {
    init: function() {
      console.log('[yandex] init');
      return Promise.resolve({
        environment: { i18n: { lang: '__LANG__', tld: 'ru' } },
        deviceInfo: { type: 'desktop' },
        serverTime: function() { return Date.now(); },
        features: {
          LoadingAPI: { ready: function() { console.log('[yandex] loadingReady'); } },
          GameplayAPI: {
            start: function() { console.log('[yandex] gameplayStart'); },
            stop: function() { console.log('[yandex] gameplayStop'); },
          },
          PluginEngineDataReporterAPI: { report: function() {} },
          GamesAPI: { getAllGames: function() { return Promise.resolve({ games: [] }); } },
        },
        leaderboards: leaderboards,
        getLeaderboards: function() { return Promise.resolve(leaderboards); },
        shortcut: {
          canShowPrompt: function() { return Promise.resolve({ canShow: false }); },
          showPrompt: function() { return Promise.resolve({ outcome: 'accepted' }); },
        },
        adv: {
          getBannerAdvStatus: function() { return Promise.resolve({ stickyAdvIsShowing: false }); },
          showFullscreenAdv: function(opts) {
            console.log('[yandex] fullscreenAdv');
            var cb = (opts && opts.callbacks) || {};
            setTimeout(function() {
              if (cb.onOpen) cb.onOpen();
              setTimeout(function() { if (cb.onClose) cb.onClose(true); }, 80);
            }, 0);
          },
          showRewardedVideo: function(opts) {
            console.log('[yandex] rewardedVideo');
            var cb = (opts && opts.callbacks) || {};
            setTimeout(function() {
              if (cb.onOpen) cb.onOpen();
              setTimeout(function() {
                if (cb.onRewarded) cb.onRewarded();
                setTimeout(function() { if (cb.onClose) cb.onClose(); }, 80);
              }, 80);
            }, 0);
          },
        },
        getPlayer: function() { return Promise.resolve(player); },
        getPayments: function() {
          return Promise.resolve({
            getCatalog: function() { return Promise.resolve([]); },
            getPurchases: function() { return Promise.resolve([]); },
            purchase: function() { return Promise.reject(new Error('mock')); },
            consumePurchase: function() { return Promise.reject(new Error('mock')); },
          });
        },
        on: function(ev) { console.log('[yandex] on', ev); },
        auth: {
          openAuthDialog: function() {
            console.log('[yandex] auth dialog');
            authorized = true;
            return Promise.resolve();
          },
        },
        feedback: {
          canReview: function() { return Promise.resolve({ value: false }); },
          requestReview: function() { return Promise.resolve({ feedbackSent: false }); },
        },
        getFlags: function() { return Promise.resolve({}); },
      });
    },
  };
})();`;

function patchedIndex() {
  let html = fs.readFileSync(path.join(BUNDLE, 'index.html'), 'utf8');
  const langScript = opt.lang ? `<script>
    try {
      Object.defineProperty(navigator, 'language', { get: () => '${opt.lang === "en" ? "en-US" : opt.lang}' });
      Object.defineProperty(navigator, 'languages', { get: () => ['${opt.lang === "en" ? "en-US" : opt.lang}'] });
    } catch(e) {}
  </script>` : '';
  if (langScript) html = html.replace(/<\/head>/, langScript + '</head>');
  const args = [];
  if (opt.fresh === '1') args.push('--config=cafe.fresh=1');
  if (opt.autoplay === '1') args.push('--config=cafe.autoplay=1');
  if (opt.level !== '0') args.push('--config=cafe.start_level=' + opt.level);
  if (opt.coins !== '0') args.push('--config=cafe.debug_coins=' + opt.coins);
  if (opt.popup) args.push('--config=cafe.debug_popup=' + opt.popup);
  html = html.replace(/var CUSTOMIZED_PARAMETERS[^;]*;|\/\/ override ProgressView[^\n]*/,
    m => m + `\nCUSTOM_PARAMETERS['engine_arguments'] = ${JSON.stringify(args)};`);
  return html;
}

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.wasm': 'application/wasm', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split('?')[0]);
  if (url === '/' || url === '/index.html') {
    res.writeHead(200, { 'Content-Type': 'text/html' });
    return res.end(patchedIndex());
  }
  if (url === '/sdk.js') {
    res.writeHead(200, { 'Content-Type': 'text/javascript' });
    const seed = opt.save && fs.existsSync(opt.save) ? fs.readFileSync(opt.save, 'utf8') : '';
    return res.end(YANDEX_MOCK.replace('__AUTH_INIT__', opt.unauthorized === '1' ? 'false' : 'true')
      .replace('__LANG__', opt.lang || 'ru')
      .replace('__PLAYER_DATA__', JSON.stringify(seed ? { save: seed } : {})));
  }
  const file = path.join(path.resolve(BUNDLE), url);
  if (!file.startsWith(path.resolve(BUNDLE)) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
    res.writeHead(404); return res.end();
  }
  res.writeHead(200, { 'Content-Type': MIME[path.extname(file)] || 'application/octet-stream' });
  fs.createReadStream(file).pipe(res);
});

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function main() {
  await new Promise(r => server.listen(PORT, r));
  const profile = path.join(require('os').tmpdir(), 'cafe_smoke_profile_' + Date.now());
  const browserArgs = [
    '--headless=new', `--remote-debugging-port=${DEBUG_PORT}`, `--user-data-dir=${profile}`,
    `--window-size=${VW + 40},${VH + 80}`, '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
    '--autoplay-policy=no-user-gesture-required', '--no-first-run',
  ];
  if (opt.lang) browserArgs.push(`--lang=${opt.lang === 'en' ? 'en-US' : opt.lang}`);
  browserArgs.push('about:blank');
  const browser = spawn(BROWSER, browserArgs, { stdio: 'ignore' });

  let targets;
  for (let i = 0; i < 150; i++) {
    try { targets = await (await fetch(`http://127.0.0.1:${DEBUG_PORT}/json`)).json(); break; } catch { await sleep(200); }
  }
  const page = targets && targets.find(t => t.type === 'page');
  if (!page) {
    console.error('browser did not start');
    spawn('taskkill', ['/PID', String(browser.pid), '/T', '/F'], { stdio: 'ignore' });
    process.exit(1);
  }
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));
  let id = 0;
  const pending = new Map();
  const logs = [];
  ws.addEventListener('message', ev => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.consoleAPICalled') {
      logs.push(m.params.args.map(a => a.value !== undefined ? a.value : a.description).join(' '));
    } else if (m.method === 'Runtime.exceptionThrown') {
      logs.push('EXCEPTION ' + JSON.stringify(m.params.exceptionDetails).slice(0, 400));
    }
  });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });

  await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: VW, height: VH, deviceScaleFactor: Number(opt.dpr), mobile: false });
  await send('Page.navigate', { url: `http://127.0.0.1:${PORT}/?platform_id=${encodeURIComponent(opt.platform)}` });

  const t0 = Date.now();
  for (const [t, x, y] of CLICKS) {
    setTimeout(async () => {
      // GLFW tracks the cursor from move events: move first
      await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y });
      await sleep(50);
      await send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
      await sleep(60);
      await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
    }, t * 1000);
  }
  for (const s of opt.shots.split(',').filter(Boolean).map(Number)) {
    while (Date.now() - t0 < s * 1000) await sleep(100);
    const r = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(path.join(OUT, `web_${s}s.png`), Buffer.from(r.data, 'base64'));
  }
  while (Date.now() - t0 < Number(opt.secs) * 1000) await sleep(200);
  fs.writeFileSync(path.join(OUT, 'web_console.txt'), logs.join('\n'));
  ws.close();
  spawn('taskkill', ['/PID', String(browser.pid), '/T', '/F'], { stdio: 'ignore' });
  // headless Edge re-parents its helpers: also kill everything started with this profile
  const ps = "Get-CimInstance Win32_Process -Filter \"Name='msedge.exe' OR Name='chrome.exe'\" | " +
    `Where-Object { $_.CommandLine -like '*${path.basename(profile)}*' } | ` +
    'ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }';
  spawnSync('powershell.exe', ['-NoProfile', '-Command', ps], { stdio: 'ignore', timeout: 5000 });
  await sleep(300);
  server.close();
  console.log(`console lines: ${logs.length}`);
  const errors = logs.filter(l => /ERROR|EXCEPTION|attempt to|stack traceback/i.test(l));
  console.log(errors.slice(0, 30).join('\n') || 'no errors');
  process.exit(0);
}
main().catch(e => { console.error(e); process.exit(1); });
