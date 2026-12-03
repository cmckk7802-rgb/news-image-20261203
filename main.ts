// news-image-20261203 — entry program (Node 22, standard library only).
//
// The entry image is entry.png, drawn by draw.py in this same repository.
// This program's only job is to place an exact copy of it at
// /output/entry.png, the path the grader reads.
//
// Local run:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// MAKEFUN_OUTPUT_DIR is the local stand-in for /output. It is honoured
// as-is; the program never writes anywhere else.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const targetDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const target = join(targetDir, "entry.png");

// The source must be a whole PNG within the gate's limits (at most
// 1 MiB and 1024 by 1024 pixels). Check the header before copying so a
// local run fails loudly instead of shipping a picture the gate refuses.
const head = readFileSync(source).subarray(0, 33);
const isPng =
  head.length >= 24 &&
  head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47 &&
  head[4] === 0x0d && head[5] === 0x0a && head[6] === 0x1a && head[7] === 0x0a &&
  head.subarray(12, 16).toString("latin1") === "IHDR";
if (!isPng) {
  throw new Error("entry.png is not a PNG file");
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const bytes = statSync(source).size;
if (bytes > 1048576) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB limit`);
}
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

if (!existsSync(targetDir)) {
  mkdirSync(targetDir, { recursive: true });
}
copyFileSync(source, target);
console.log(`copied entry.png (${width}x${height}, ${bytes} bytes) to ${target}`);
