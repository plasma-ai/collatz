"""Separate finite comparison of the decoder and reduced-center compiler."""
from paths import OUT, ASSETS
import json
from fractions import Fraction as F
from pathlib import Path
from core import counts, step, inverse
from heads import decode, heads, CYCLES, forward_rational, inv_word
B = 11
levels = {0: [('', 0, 0)]}
offsets = {}
for b in range(B + 1):
    for word, a, D in levels.get(b, []):
        if not decode(a, b, D) == word:
            raise RuntimeError('decode(a, b, D) == word')
        for ch, da, db in (('o', 1, 1), ('u', 1, 2), ('p', 0, 2)):
            nb = b + db
            if nb > B:
                continue
            nd = 3 * D if ch == 'o' else (3 * D if ch == 'u' else D) + 2 ** b
            levels.setdefault(nb, []).append((word + ch, a + da, nd))
queries = words = 0
for center, cycle in CYCLES.items():
    by_value = {}
    for b, lv in levels.items():
        for word, a, D in lv:
            if word.startswith(cycle):
                continue
            z = F(3 ** a * center + D, 2 ** b)
            by_value.setdefault(z, set()).add((a, b, word))
            words += 1
    for z, want in by_value.items():
        got = {row for row in heads(z, center) if row[1] <= B}
        if not got == want:
            raise RuntimeError((center, z, got, want))
        queries += 1
source = ASSETS / 'zero_head_replays.json'
old = json.loads(source.read_text())['replays']
replays = 0
for row in old:
    c, g, h, r, q = (row[k] for k in ('c', 'g', 'h', 'r', 'q'))
    cycle = CYCLES[c + 1]
    ac, bc = counts(cycle)
    ag, bg = counts(g)
    ah, bh = counts(h)
    if not forward_rational(g, c + 1) == forward_rational(h, 0):
        raise RuntimeError('forward_rational(g, c + 1) == forward_rational(h, 0)')
    n = c + 2 ** (bc * r) * q
    x = n
    for ch in cycle * r + g:
        x, l = step(x)
        if not l == ch:
            raise RuntimeError('l == ch')
    K = ac * r + ag - ah
    if not K >= 0:
        raise RuntimeError('K >= 0')
    H = inv_word(h) + 'V' * K
    m = inverse(x, H)
    if not (m is not None and m + 1 == F(2) ** (ac * r + bh - ah - bg + ag) * q):
        raise RuntimeError('m is not None and m + 1 == F(2) ** (ac * r + bh - ah - bg + ag) * q')
    if not 0 <= m < n:
        raise RuntimeError('0 <= m < n')
    y = m
    for _ in H:
        y, l = step(y)
    if not y == x:
        raise RuntimeError('y == x')
    replays += 1
out = dict(binary_budget=B, reduced_words=words, center_queries=queries, E3_literal_replays=replays)
(OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2))
print(json.dumps(out))
