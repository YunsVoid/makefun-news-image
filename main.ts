// Entry program for make.fun news-image-20261203.
//
// The picture itself is drawn by draw.py (Pillow) and stored in this
// repository as entry.png. This program only carries that file to the
// output directory, after checking it is a real PNG inside the limits
// (at most 1 MiB, at most 1024 by 1024 pixels). No network, no clock,
// no randomness: two runs write the same bytes.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const TARGET = join(OUT_DIR, "entry.png");

const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function fail(message: string): never {
  console.error(`entry: ${message}`);
  process.exit(1);
}

// The file must exist and be a whole PNG within the size limit.
let bytes: Buffer;
try {
  bytes = readFileSync(SOURCE);
} catch {
  fail(`cannot read ${SOURCE}`);
}
if (bytes.length > 1048576) fail(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
if (!bytes.subarray(0, 8).equals(PNG_SIGNATURE)) fail("entry.png is not a PNG");

// The IHDR chunk (bytes 16..24) carries the pixel size; check the limits.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) fail(`entry.png is ${width}x${height}, over the 1024x1024 limit`);

// Copy it to the output directory, byte for byte.
mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SOURCE, TARGET);
const written = statSync(TARGET);
if (written.size !== bytes.length) fail("copied file size does not match entry.png");
console.log(`entry: wrote ${TARGET} (${width}x${height}, ${bytes.length} bytes)`);
