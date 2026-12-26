// Offline ordinary-text BPE for this benchmark. Requires Node 24 and the
// o200k_base.tiktoken asset pinned by openai/tiktoken openai_public.py.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import assert from 'node:assert/strict';
const bytes = readFileSync(process.argv[2]);
assert.equal(createHash('sha256').update(bytes).digest('hex'),
  '446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d');
const ranks = new Map();
for (const line of bytes.toString().trim().split('\n')) {
  const [base64, rank] = line.split(' ');
  ranks.set(Buffer.from(base64, 'base64').toString('latin1'), Number(rank));
}
assert.equal(ranks.size, 199998);
const split = /[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}]*[\p{Ll}\p{Lm}\p{Lo}\p{M}]+(?i:'s|'t|'re|'ve|'m|'ll|'d)?|[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}]+[\p{Ll}\p{Lm}\p{Lo}\p{M}]*(?i:'s|'t|'re|'ve|'m|'ll|'d)?|\p{N}{1,3}| ?[^\p{White_Space}\p{L}\p{N}]+[\r\n/]*|\p{White_Space}*[\r\n]+|\p{White_Space}+(?![^\p{White_Space}])|\p{White_Space}+/gu;
function tokenize(text) {
  const pieces = text.match(split) ?? [];
  assert.equal(pieces.join(''), text);
  return pieces.flatMap(piece => {
    const key = Buffer.from(piece).toString('latin1');
    if (ranks.has(key)) return [ranks.get(key)];
    const parts = [...key];
    for (;;) {
      let best = Infinity, at = -1;
      for (let i=0; i+1<parts.length; i++) {
        const rank = ranks.get(parts[i]+parts[i+1]);
        if (rank < best) { best = rank; at = i; }
      }
      if (at < 0) break;
      parts.splice(at, 2, parts[at] + parts[at+1]);
    }
    return parts.map(part => ranks.get(part));
  });
}
assert.deepEqual(tokenize('hello world'), [24912,2375]);
assert.deepEqual(tokenize('antidisestablishmentarianism'), [493,129901,376,160388,21203,2367]);
const rows = JSON.parse(readFileSync(0,'utf8'));
console.log(JSON.stringify(rows.map(row=>row.map(text=>tokenize(text).length))));
