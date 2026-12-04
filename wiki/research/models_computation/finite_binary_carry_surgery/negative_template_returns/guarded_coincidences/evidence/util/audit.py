"""Exact bounded-graph and scaling audit; no unbounded orbit cutoff."""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd

from .common import ASSETS, require


def cycle(q: int, x: int, a: int = 3) -> list[int]:
    """Reconstruct only the fixed fixtures; an exhausted guard is a failure."""
    first = x
    out = []
    while not out or x != first:
        require(
            len(out) < 100000 and abs(x) < 10**12,
            'fixed cycle fixture reconstruction bound',
        )
        require(x not in out, 'x not in out')
        out.append(x)
        x = (a * x + q) // 2 if x % 2 else x // 2
    return out


def bounded(q: int, B: int) -> list[list[int]]:
    """Every positive cycle with maximum strictly below B, including q-multiples."""
    seen = bytearray(B)
    found = []
    for start in range(1, B):
        if seen[start]:
            continue
        path, where = ([], {})
        x = start
        while 0 < x < B and (not seen[x]) and (x not in where):
            where[x] = len(path)
            path.append(x)
            x = (3 * x + q) // 2 if x % 2 else x // 2
        if x in where:
            c = path[where[x] :]
            i = c.index(min(c))
            found.append(c[i:] + c[:i])
        for y in path:
            seen[y] = 1
    return sorted(found, key=max)


def carry(w: str) -> int:
    """Compute the offset-free affine carry of a binary word."""
    c, d = (0, 1)
    for b in w:
        if int(b):
            c = 3 * c + d
        d *= 2
    return c


def word(c: list[int]) -> str:
    """Read the physical parity word of the supplied integer rows."""
    return ''.join(str(x % 2) for x in c)


def run() -> dict[str, object]:
    """Check every retained candidate and the complete bounded controls."""
    claimed = json.loads((ASSETS / 'isolation_candidates.json').read_text())
    cache = {}
    rejected, passed = ([], [])
    for row in claimed:
        q, lo, hi = (row['q'], row['min'], row['max'])
        c = cycle(q, lo)
        require(sum(x % 2 for x in c) == row['K'], 'candidate odd-count field')
        require(
            (max(c), len(c), word(c)) == (hi, row['N'], row['word']),
            "(max(c), len(c), word(c)) == (hi, row['N'], row['word'])",
        )
        require(gcd(*c, q) == 1, 'gcd(*c, q) == 1')
        if q not in cache:
            cache[q] = bounded(q, max(r['max'] for r in claimed if r['q'] == q))
        blockers = [z for z in cache[q] if lo <= max(z) < hi]
        if blockers:
            rejected.append({'q': q, 'source': c, 'smaller': blockers})
        else:
            passed.append(row)
    least = []
    for q, lo, hi in [(149, 667, 11596), (1753, 6431, 25868)]:
        c = cycle(q, lo)
        require(max(c) == hi, 'max(c) == hi')
        smaller = bounded(q, hi)
        require(smaller == [[q, 2 * q]], 'smaller == [[q, 2 * q]]')
        least.append({'q': q, 'source': c, 'smaller': smaller})
    source = [8, 4, 2, 1, 7, 16]
    require(cycle(11, 8) == source, 'cycle(11, 8) == source')
    smaller = bounded(11, 16)
    require(not smaller, 'not smaller')
    y = [F(3 * source[i] + 2 * source[(i - 1) % 6], 5) for i in range(6)]
    ow = '000101'
    formal, t = ([], y[0])
    for b in ow:
        formal.append(t)
        t = (3 * t + 11) / 2 if b == '1' else t / 2
    require(t == y[0], 't == y[0]')
    require(max(formal) < max(source), 'max(formal) < max(source)')
    scaled = [int(5 * x) for x in formal]
    require(cycle(55, scaled[0]) == scaled, 'cycle(55, scaled[0]) == scaled')
    require(max(scaled) < 5 * max(source), 'max(scaled) < 5 * max(source)')
    require(
        carry('0110') * 3 + carry('0011') * 2 == 5 * carry('0101'),
        "carry('0110') * 3 + carry('0011') * 2 == 5 * carry('0101')",
    )
    windows = []
    for row in passed:
        q = row['q']
        c = cycle(q, row['min'])
        failures = []
        for x in c:
            xi = F(x, q)
            for k in range(1, 80):
                r = x * pow(q, -1, 2**k) % 2**k
                if xi < r:
                    failures.append(k)
                    break
        windows.append(
            {
                'q': q,
                'minimum': row['min'],
                'first': min(failures),
                'last': max(failures),
            }
        )
    result = {
        'claimed_count': len(claimed),
        'certified_count': len(passed),
        'rejected': rejected,
        'certified': passed,
        'leastmax': least,
        'denominator_prime': {
            'q': 11,
            'L': 5,
            'source': source,
            'formal_output': list(map(str, formal)),
            'output_word': ow,
            'q55_source': [5 * x for x in source],
            'q55_output': scaled,
        },
        'windows': windows,
    }
    return result
