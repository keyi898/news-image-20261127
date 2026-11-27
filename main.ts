// news-image-20261127 — entry program (Node 22, standard library only).
//
// The repository ships a finished image (entry.png). This program validates
// it against the competition limits and copies it to the output directory.
// It is deterministic: every run writes the exact same bytes.

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576; // 1 MiB
const MAX_DIM = 1024;

const repoDir = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(repoDir, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const outPath = join(outDir, "entry.png");

function fail(message) {
  console.error(`entry: ${message}`);
  process.exit(1);
}

if (!existsSync(sourcePath)) fail("entry.png not found next to main.ts");

const size = statSync(sourcePath).size;
if (size === 0) fail("entry.png is empty");
if (size > MAX_BYTES) fail(`entry.png is ${size} bytes, over the ${MAX_BYTES} limit`);

const bytes = readFileSync(sourcePath);
const isPng =
  bytes.length > 8 &&
  bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e && bytes[3] === 0x47;
const isJpeg = bytes.length > 2 && bytes[0] === 0xff && bytes[1] === 0xd8;
if (!isPng && !isJpeg) fail("entry.png is neither PNG nor JPEG by magic bytes");

function checkDimensions(width, height, kind) {
  if (width === 0 || height === 0) fail(`entry.png (${kind}) has zero dimensions`);
  if (width > MAX_DIM || height > MAX_DIM) {
    fail(`entry.png is ${width}x${height}, over ${MAX_DIM}x${MAX_DIM}`);
  }
  console.log(`entry: ${kind} ${width}x${height}, ${size} bytes — within limits`);
}

if (isPng) {
  // IHDR width/height are big-endian uint32 at offsets 16 and 20.
  checkDimensions(bytes.readUInt32BE(16), bytes.readUInt32BE(20), "PNG");
  // A whole PNG ends with the IEND chunk: length 0, "IEND", CRC.
  const tail = bytes.subarray(bytes.length - 12);
  const hasIend =
    tail.length === 12 &&
    tail[4] === 0x49 && tail[5] === 0x45 && tail[6] === 0x4e && tail[7] === 0x44;
  if (!hasIend) fail("entry.png PNG is truncated (no IEND chunk)");
} else {
  // Walk JPEG segments to the start-of-frame marker for dimensions,
  // and require the end-of-image marker (FF D9) at the very end.
  let offset = 2;
  let dims = null;
  while (offset + 4 <= bytes.length) {
    if (bytes[offset] !== 0xff) break;
    const marker = bytes[offset + 1];
    if (marker === 0xc0 || marker === 0xc2) {
      dims = { height: bytes.readUInt16BE(offset + 5), width: bytes.readUInt16BE(offset + 7) };
      break;
    }
    offset += 2 + bytes.readUInt16BE(offset + 2);
  }
  if (!dims) fail("entry.png JPEG has no start-of-frame segment");
  checkDimensions(dims.width, dims.height, "JPEG");
  if (bytes[bytes.length - 2] !== 0xff || bytes[bytes.length - 1] !== 0xd9) {
    fail("entry.png JPEG is truncated (no end-of-image marker)");
  }
}

mkdirSync(outDir, { recursive: true });
copyFileSync(sourcePath, outPath);
console.log(`entry: wrote ${outPath}`);
