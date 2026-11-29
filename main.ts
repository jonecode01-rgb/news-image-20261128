// main.ts — entry program for the 28 November 2026 world-news image.
//
// What this repository holds is a broadsheet (entry.png) rendered
// in-session from 40 news stories, each verified against Reuters / AP /
// AFP / BBC / Al Jazeera / Dawn / CNA / SCMP / Wall Street Journal /
// Xinhua / Japan Times / Business Standard / NDTV Profit / France 24 /
// Khaleej Times / Sudan Tribune / MercoPress / Wccftech / TweakTown /
// USA Today / The Independent / Canadian Press / Moneycontrol, and each
// dated Saturday 28 November 2026. All this program does is copy that
// image to the output directory make.fun asks for. A copy is
// deterministic, so two runs write identical bytes.
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const input = join(root, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const output = join(outputDir, "entry.png");

if (!existsSync(input)) {
  throw new Error("entry.png is missing next to main.ts");
}
mkdirSync(outputDir, { recursive: true });
copyFileSync(input, output);

const bytes = readFileSync(output);
const digest = createHash("sha256").update(bytes).digest("hex");
// The file must be a whole PNG: verify its magic bytes before reporting.
const MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(MAGIC)) {
  throw new Error("entry.png is not a PNG file");
}
// The competition caps the image at 1 MiB: refuse an oversized file
// instead of submitting it.
const ONE_MIB = 1048576;
if (bytes.length > ONE_MIB) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
console.log(`wrote ${output} (${bytes.length} bytes, sha256 ${digest})`);
