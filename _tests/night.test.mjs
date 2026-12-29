// Every picture of the app has a night twin: assets/js/theme.js turns assets/scene/<path> into
// assets/scene/night/<path> in the dark theme, so a picture with no twin would show broken there.
// Runs on the repo itself, no build needed:
//   node --test _tests/night.test.mjs
import { test } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SCENE = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'assets', 'scene');
const NIGHT = path.join(SCENE, 'night');
// Shown by no page: the link preview's cut-out of the family (_og/og-image.html), which has one look.
const DAY_ONLY = new Set(['family.webp']);

function files(dir, skip) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const p = path.join(dir, e.name);
    if (p === skip) return [];
    return e.isDirectory() ? files(p, skip) : [p];
  });
}
const day = files(SCENE, NIGHT).map((f) => path.relative(SCENE, f)).filter((f) => !DAY_ONLY.has(f)).sort();
const night = files(NIGHT).map((f) => path.relative(NIGHT, f)).sort();

test('every day picture has a night twin', () => {
  assert.deepEqual(day.filter((f) => !night.includes(f)), []);
});

test('every night picture has a day picture', () => {
  assert.deepEqual(night.filter((f) => !day.includes(f)), []);
});

// A WebP's size, read from its header: the lossy (VP8), lossless (VP8L) and extended (VP8X) layouts.
function sizeOf(file) {
  const b = fs.readFileSync(file);
  const kind = b.toString('ascii', 12, 16);
  if (kind === 'VP8 ') return [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff];
  if (kind === 'VP8L') { const n = b.readUInt32LE(21); return [(n & 0x3fff) + 1, ((n >> 14) & 0x3fff) + 1]; }
  if (kind === 'VP8X') return [b.readUIntLE(24, 3) + 1, b.readUIntLE(27, 3) + 1];
  throw new Error(`not a WebP: ${file}`);
}

test('a night twin is the size of its day picture, so nothing moves when the theme turns', () => {
  const off = day.filter((f) => f.endsWith('.webp') && night.includes(f))
    .filter((f) => sizeOf(path.join(SCENE, f)).join('x') !== sizeOf(path.join(NIGHT, f)).join('x'));
  assert.deepEqual(off, []);
});
