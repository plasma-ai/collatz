"""Bounded forward-chord search; no claim beyond its declared finite domain."""

import json
from math import gcd
from pathlib import Path

from .first_tests import need, odd_part

ROOT = Path(__file__).resolve().parents[1] / 'output'


def test(limit=100000, steps=12):
    hits = {i: [] for i in range(1, steps + 1)}
    counts = {i: 0 for i in range(1, steps + 1)}
    for n in range(1, limit + 1, 2):
        if n % 3 == 0:
            continue
        x = n
        word = []
        for length in range(1, steps + 1):
            x, a = odd_part(3 * x + 1)
            word.append(a)
            if x == n:
                break
            g = gcd(n, x)
            if g == 1:
                continue
            y, e = odd_part(3 * (n // g) + 1)
            if y != x // g:
                continue
            counts[length] += 1
            if len(hits[length]) < 5:
                hits[length].append(
                    dict(
                        source=n,
                        endpoint=x,
                        gcd=g,
                        word=word.copy(),
                        quotient_row=[n // g, e, x // g],
                    )
                )
    need(counts[1] == 0 and counts[2] == 0, 'one- and two-step proper chords excluded')
    result = dict(limit=limit, steps=steps, counts=counts, examples=hits)
    (ROOT / 'chord_search.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    test()
