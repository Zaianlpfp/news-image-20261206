// news-image-20261206 entry (Node 22, standard library only).
//
// The front page is rendered by compose.py into entry.png beside this file.
// This program only validates that image and copies it to the output
// directory the grader reads (/output, or $MAKEFUN_OUTPUT_DIR locally).
// A copy is deterministic by construction: the same bytes every run.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";

const ENTRY = new URL("./entry.png", import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const DEST = join(OUT_DIR, "entry.png");

const MAX_BYTES = 1_048_576;
const SIDE = 1024;

function fail(message: string): never {
  console.error(`gate: ${message}`);
  process.exit(1);
}

function pngDims(buf: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24) return null;
  for (let i = 0; i < 8; i++) if (buf[i] !== sig[i]) return null;
  if (buf.toString("ascii", 12, 16) !== "IHDR") return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

// A whole PNG ends with a 12-byte IEND chunk: length 0, type "IEND", CRC.
function hasIend(buf: Buffer): boolean {
  if (buf.length < 12) return false;
  const tail = buf.subarray(buf.length - 12);
  return (
    tail.readUInt32BE(0) === 0 &&
    tail.toString("ascii", 4, 8) === "IEND"
  );
}

if (!existsSync(ENTRY)) fail("entry.png missing next to main.ts");
const data = readFileSync(ENTRY);
if (data.length === 0) fail("entry.png is empty");
if (data.length > MAX_BYTES) {
  fail(`entry.png is ${data.length} bytes (max ${MAX_BYTES})`);
}
const dims = pngDims(data);
if (dims === null) fail("entry.png is not a PNG");
if (!hasIend(data)) fail("entry.png is truncated (no IEND chunk)");
if (dims.width !== SIDE || dims.height !== SIDE) {
  fail(`entry.png is ${dims.width}x${dims.height} (must be ${SIDE}x${SIDE})`);
}

mkdirSync(dirname(DEST), { recursive: true });
copyFileSync(ENTRY, DEST);

const sha = (b: Buffer) => createHash("sha256").update(b).digest("hex");
if (sha(readFileSync(DEST)) !== sha(data)) {
  fail("copy mismatch: output differs from entry.png");
}
const written = statSync(DEST).size;
console.log(`copied entry.png (${written} bytes, ${dims.width}x${dims.height}) -> ${DEST}`);
