// Captures localized Yandex Games store screenshots:
// 6 languages x 2 orientations x 5 scenes = 60 PNGs.
// Portrait: 1080x1920 (720x1280 CSS @ dpr 1.5), landscape: 1920x1080 (1280x720 @ dpr 1.5).
// Requires a built bundle in bundle/web/CafeTiles (sh tools/build_web.sh release).
// Usage: node tools/capture_yandex_shots.js [--langs=ru,en,tr,de,es,pt] [--concurrency=2]
const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawn } = require("child_process");

const root = path.resolve(__dirname, "..");
const bundle = path.join(root, "bundle", "web", "CafeTiles");
const smoke = path.join(root, "tools", "web_smoke.js");
const outRoot = path.join(root, "screenshots", "yandex");
const opt = {
	langs: "ru,en,tr,de,es,pt",
	orients: "1080x1920,1920x1080",
	scenes: "01_gameplay,02_decor,03_win,04_album,05_menu",
	concurrency: "2",
};
for (const arg of process.argv.slice(2)) {
	const m = arg.match(/^--(\w+)=(.*)$/);
	if (m) opt[m[1]] = m[2];
}
const LANGS = opt.langs.split(",").filter(Boolean);
const CONCURRENCY = Math.max(1, Number(opt.concurrency) || 2);

if (!fs.existsSync(path.join(bundle, "index.html"))) {
	console.error("Missing bundle:", bundle, "- run: sh tools/build_web.sh release");
	process.exit(1);
}

// Seed save: upgraded cafe (cafe level 4), populated album, no one-time tutorial tips,
// saved coins for the decor shop. Gives clean, rich store screenshots.
const tips = ["gold", "boosters", "combo", "order", "showcase", "full", "cloche", "vip", "blocked", "tutorial"];
const seedSave =
	'{["version"]=1,["level"]=12,["coins"]=1240,' +
	'["decor"]={["wall"]=2,["counter"]=1,["lights"]=2,["plants"]=1,["floor"]=1,["kitchen"]=2,["flowers"]=2},' +
	'["boosters"]={["undo"]=3,["shuffle"]=2,["rush"]=1},["sound"]=true,["music"]=true,' +
	'["stars"]={[1]=3,[2]=3,[3]=3,[4]=3,[5]=3},' +
	`["tips"]={${tips.map((k) => `["${k}"]=true`).join(",")}},` +
	'["missions"]={["done"]=3,["serial"]=3},["star_chest"]=7,["streak"]=2,["cafe_level"]=4,' +
	'["album"]={["guests"]={[1]=10,[2]=24,[3]=50,[4]=6,[5]=10,[6]=3,[7]=24,[8]=10},' +
	'["food"]={[1]=20,[2]=45,[3]=6,[4]=10,[5]=20,[6]=3,[7]=6,[8]=10,[9]=20,[10]=6,[11]=3,[12]=10}}}';
const tmpRoot = path.join(os.tmpdir(), "cafe_yandex_shots");
fs.mkdirSync(tmpRoot, { recursive: true });
const seedFile = path.join(tmpRoot, "seed.txt");
fs.writeFileSync(seedFile, seedSave, "utf8");

const ORIENTS = [
	{ name: "1080x1920", size: "720x1280", expected: [1080, 1920] },
	{ name: "1920x1080", size: "1280x720", expected: [1920, 1080] },
].filter((o) => opt.orients.split(",").includes(o.name));
const SCENES = [
	{ id: "01_gameplay", popup: "", autoplay: "1", shots: { "1080x1920": 20, "1920x1080": 16 } },
	{ id: "02_decor", popup: "decor", autoplay: "0", shots: { "1080x1920": 12, "1920x1080": 12 } },
	{ id: "03_win", popup: "win", autoplay: "0", shots: { "1080x1920": 12, "1920x1080": 12 } },
	{ id: "04_album", popup: "album", autoplay: "0", shots: { "1080x1920": 12, "1920x1080": 12 } },
	{ id: "05_menu", popup: "menu", autoplay: "0", shots: { "1080x1920": 12, "1920x1080": 12 } },
].filter((s) => opt.scenes.split(",").includes(s.id));

const jobs = [];
for (const lang of LANGS) {
	for (const orient of ORIENTS) {
		for (const scene of SCENES) jobs.push({ lang, orient, scene });
	}
}

function run(cmd, args) {
	return new Promise((resolve) => {
		const child = spawn(cmd, args, { cwd: root, stdio: ["ignore", "pipe", "pipe"] });
		let out = "";
		child.stdout.on("data", (d) => (out += d.toString()));
		child.stderr.on("data", (d) => (out += d.toString()));
		child.on("close", (code) => resolve({ code, out }));
		child.on("error", (e) => resolve({ code: -1, out: String(e) }));
	});
}

function pngSize(file) {
	const b = fs.readFileSync(file);
	if (b.length < 24 || b.readUInt32BE(0) !== 0x89504e47) return null;
	return [b.readUInt32BE(16), b.readUInt32BE(20)];
}

let done = 0;
let failed = 0;
const total = jobs.length;
const queue = jobs.slice();

async function capture(job) {
	const { lang, orient, scene } = job;
	const shot = scene.shots[orient.name];
	const tag = `${lang}_${orient.name}_${scene.id}`;
	const tmpOut = path.join(tmpRoot, "out", tag);
	fs.rmSync(tmpOut, { recursive: true, force: true });
	const args = [
		smoke, bundle, tmpOut,
		`--size=${orient.size}`, "--dpr=1.5", `--lang=${lang}`,
		"--level=8", "--fresh=0", `--save=${seedFile}`,
		`--autoplay=${scene.autoplay}`, `--shots=${shot}`, `--secs=${shot + 1}`,
	];
	if (scene.popup) args.push(`--popup=${scene.popup}`);
	const res = await run(process.execPath, args);
	const src = path.join(tmpOut, `web_${shot}s.png`);
	let err = res.code !== 0 ? `exit ${res.code}` : "";
	if (!err && !fs.existsSync(src)) err = "screenshot missing";
	if (!err) {
		const size = pngSize(src);
		if (!size || size[0] !== orient.expected[0] || size[1] !== orient.expected[1]) {
			err = `bad size ${size ? size.join("x") : "?"}`;
		}
	}
	if (err) return { ok: false, err: `${tag}: ${err}\n${res.out.slice(-800)}` };
	const dstDir = path.join(outRoot, lang, orient.name);
	fs.mkdirSync(dstDir, { recursive: true });
	const dst = path.join(dstDir, `${scene.id}.png`);
	fs.copyFileSync(src, dst);
	fs.rmSync(tmpOut, { recursive: true, force: true });
	return { ok: true, dst };
}

async function worker() {
	while (queue.length) {
		const job = queue.shift();
		let r = await capture(job);
		if (!r.ok) {
			console.log("retry after error:", r.err.split("\n")[0]);
			r = await capture(job);
		}
		done++;
		if (r.ok) {
			failed += 0;
			console.log(`[${done}/${total}] ${path.relative(root, r.dst).replace(/\\/g, "/")}`);
		} else {
			failed++;
			console.error(`[${done}/${total}] FAILED ${r.err}`);
		}
	}
}

(async () => {
	const t0 = Date.now();
	console.log(`Capturing ${total} screenshots (${LANGS.length} languages, concurrency ${CONCURRENCY})...`);
	await Promise.all(Array.from({ length: CONCURRENCY }, worker));
	console.log(`Done in ${((Date.now() - t0) / 1000).toFixed(1)}s; failed: ${failed}`);
	process.exit(failed ? 1 : 0);
})();
