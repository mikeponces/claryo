// Every sentence on the site reads at 7th grade or lower (founder, 2026-12-31).
//
//   SITE=~/.cache/claryo-site/_site node --test _tests/reading.test.mjs   (after serve_site.sh --build)
//
// The score is the Automated Readability Index, the formula behind the Hemingway app: long words and
// long sentences raise it, and a score of 8 is 7th grade. It cannot tell whether a sentence makes
// sense, so a pass is the floor, not the goal. The legal texts are left out: they are the app's own.
import assert from 'node:assert/strict';
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { homedir } from 'node:os';
import test from 'node:test';

const SITE = (process.env.SITE ?? '~/.cache/claryo-site/_site').replace(/^~/, homedir());
const LIMIT = 8;       // 7th grade
const SHORTEST = 10;   // in a shorter sentence one long name decides the score
// The founder approved this line as written (2026-12-31); it scores 8.4.
const APPROVED = ['If Mike died today, his insurance and savings would support his family for about 5 years.'];
const SKIP = ['privacy', 'terms', '_', 'assets'];

const pages = (dir) => readdirSync(dir).flatMap((f) => {
  const path = join(dir, f);
  if (SKIP.some((s) => relative(SITE, path).startsWith(s))) return [];
  return statSync(path).isDirectory() ? pages(path) : f.endsWith('.html') ? [path] : [];
});

const ENTITIES = { '&amp;': '&', '&quot;': '"', '&#39;': "'", '&lt;': '<', '&gt;': '>', '&nbsp;': ' ' };

export const sentences = (html) => {
  const main = (html.match(/<main[\s\S]*<\/main>/) ?? [html])[0]
    .replace(/<(script|style|noscript|svg|nav|button)\b[\s\S]*?<\/\1>/g, ' ')
    .replace(/<span class="(?:p|t|blk)\b[^>]*>[^<]*<\/span>/g, ' ');   // a tile's pillar and name are not its sentence
  return [...main.matchAll(/<(p|li|summary)\b[^>]*>([\s\S]*?)(?=<\/\1>|<(?:p|li|ol|ul|h2)\b)/g)]
    .map((m) => m[2].replace(/<[^>]+>/g, ' ').replace(/&[#\w]+;/g, (e) => ENTITIES[e] ?? ' ').replace(/\s+/g, ' ').trim())
    .flatMap((text) => text.split(/(?<=[.?!])\s+(?=[A-Z₱\d“])/));
};

export const grade = (sentence) => {
  const words = sentence.match(/[A-Za-z][A-Za-z'’-]*|[₱\d][\d,.%KM]*/g) ?? [];
  // A figure counts as a three-letter word: "₱3,086,000" is not a hard word.
  const letters = words.reduce((n, w) => n + (/^[A-Za-z]/.test(w) ? w.replace(/[^A-Za-z]/g, '').length : 3), 0);
  return { words: words.length, score: words.length ? 4.71 * letters / words.length + 0.5 * words.length - 21.43 : 0 };
};

const found = pages(SITE);

test('the site is built', () => assert.ok(found.length >= 18, `${found.length} pages under ${SITE}`));

for (const path of found) {
  test(relative(SITE, path), () => {
    const all = sentences(readFileSync(path, 'utf8'));
    assert.ok(all.length > 0, 'no sentences found');
    const hard = all.map((s) => ({ s, ...grade(s) })).filter((g) => g.words >= SHORTEST && g.score > LIMIT && !APPROVED.includes(g.s));
    assert.deepEqual(hard.map((g) => `${g.score.toFixed(1)}  ${g.s}`), []);
  });
}
