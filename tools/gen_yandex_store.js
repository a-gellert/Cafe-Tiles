// Builds Yandex Games autofill files (for Nioris/yg-autofill) from docs/yandex_games.json.
// Usage: node tools/gen_yandex_store.js
const fs = require("fs");
const path = require("path");

const root = path.resolve(__dirname, "..");
const src = path.join(root, "docs", "yandex_games.json");
const outDir = path.join(root, "docs", "yandex_autofill");

const len = (s) => [...s].length;
const items = JSON.parse(fs.readFileSync(src, "utf8"));
const errors = [];

for (const x of items) {
	const e = [];
	if (len(x.title) > 50) e.push("title > 50");
	if (!/^[A-ZА-ЯЁ]/.test(x.title)) e.push("title must start with a capital letter");
	if (len(x.short_desc) > 70) e.push("short_desc > 70");
	if (/free|бесплат|на русском|Cafe Tiles/i.test(x.short_desc)) e.push("short_desc has banned text");
	if (len(x.seo_desc) < 50 || len(x.seo_desc) > 160) e.push("seo_desc must be 50..160");
	if (!/[.!]$/.test(x.seo_desc)) e.push("seo_desc must end with . or !");
	if (/[()=/\\+_]/.test(x.seo_desc)) e.push("seo_desc has forbidden symbols");
	if (len(x.about) < 100 || len(x.about) > 1000) e.push("about must be 100..1000");
	if (len(x.how_to_play) < 100 || len(x.how_to_play) > 1000) e.push("how_to_play must be 100..1000");
	if (e.length) errors.push(`${x.code}: ${e.join("; ")}`);
}

if (errors.length) {
	for (const e of errors) console.error("ERROR", e);
	process.exit(1);
}

fs.mkdirSync(outDir, { recursive: true });
for (const x of items) {
	const out = {
		lang: x.code,
		title: x.title,
		subtitle: x.short_desc,
		seo_description: x.seo_desc,
		about: x.about,
		how_to_play: x.how_to_play,
	};
	const file = path.join(outDir, `store-listing-${x.code}.json`);
	fs.writeFileSync(file, JSON.stringify(out, null, 2) + "\n", "utf8");
	console.log(
		`${path.relative(root, file)}  title ${len(x.title)}/50, short ${len(x.short_desc)}/70, ` +
			`seo ${len(x.seo_desc)}/160, about ${len(x.about)}/1000, how ${len(x.how_to_play)}/1000`
	);
}
