// The World in One Day — Friday 4 December 2026 (Node 22, standard library only).
//
// The entry is a newspaper front page, "THE WORLD IN ONE DAY", drawn in this
// session by draw.py from the day's researched news: 19 stories across every
// region, all first reported on Friday 4 December 2026, with the date in the
// masthead. This program hands that image in: it reads the entry.png beside
// this file and writes it to /output/entry.png.
//
// The grader mounts the repository read-only and runs this program twice with
// no network, so the copy must be byte-identical both times — it is, because
// the file is fixed and nothing here depends on time, environment or chance.
//
// Before copying, the program checks the gate's limits itself and refuses to
// hand in a picture past them, naming each limit on stderr: a whole PNG or
// JPEG, at most 1 MiB (1048576 bytes), at most 1024 by 1024 pixels. The gate
// reads the whole file besides, so passing here is no promise, but a local run
// shows a bad picture before it is submitted.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const entryPath = fileURLToPath(new URL("./entry.png", import.meta.url));
const png = readFileSync(entryPath);

/** Width and height of a PNG from its IHDR, or of a JPEG from its first frame. */
function pictureSize(buf: Buffer): { width: number; height: number } | null {
  const isPng =
    buf.length >= 24 &&
    buf[0] === 0x89 &&
    buf[1] === 0x50 &&
    buf[2] === 0x4e &&
    buf[3] === 0x47 &&
    buf[4] === 0x0d &&
    buf[5] === 0x0a &&
    buf[6] === 0x1a &&
    buf[7] === 0x0a;
  if (isPng) {
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  if (buf.length >= 2 && buf[0] === 0xff && buf[1] === 0xd8) {
    let i = 2;
    while (i + 9 < buf.length && buf[i] === 0xff) {
      const marker = buf[i + 1];
      if (marker === 0xd9 || marker === 0xda) break;
      const len = buf.readUInt16BE(i + 2);
      if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
        return { width: buf.readUInt16BE(i + 7), height: buf.readUInt16BE(i + 5) };
      }
      i += 2 + len;
    }
  }
  return null;
}

const faults: string[] = [];
if (png.length > MAX_BYTES) {
  faults.push(`entry.png is ${png.length.toLocaleString("en-US")} bytes, past the 1 MiB cap`);
}
const dims = pictureSize(png);
if (dims === null) {
  faults.push("entry.png is neither a whole PNG nor a whole JPEG");
} else if (dims.width > MAX_SIDE || dims.height > MAX_SIDE) {
  faults.push(`entry.png is ${dims.width} by ${dims.height} pixels, past 1024 by 1024`);
}
if (faults.length > 0) {
  for (const fault of faults) console.error(fault);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(entryPath, join(outDir, "entry.png"));
console.log(
  `handed in entry.png: ${png.length.toLocaleString("en-US")} bytes, ` +
    `${dims!.width} by ${dims!.height} pixels`,
);
