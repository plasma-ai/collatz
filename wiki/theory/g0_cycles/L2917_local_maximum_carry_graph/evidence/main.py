"""Exact tests of the whole descent state carry representation.

Checks all sources at heights 0 through 12, the reset-fiber bound, physical
aliases, failed bit-count ranks and four ordinary comparison-map cycles.
Integer arithmetic only, no external inputs or cached outputs. Runtime seconds.
"""

from __future__ import annotations

from collections import Counter
from typing import TypedDict

from tools import Checker, evidence_parser


class Expansion(TypedDict):
    """Exact physical and normalized data of one descent state jump."""

    v: int
    H: int
    q: int
    s: int
    a: int
    eps: int
    target: int
    physical: list[int]
    nodes: list[int]
    bulk_divisions: list[int]
    valid: bool


CHECK = Checker(quiet=True)


def require(ok: bool, message: str) -> None:
    """Record each optimization-safe check and stop on a broken premise."""
    CHECK.check(message, ok)
    if not ok:
        raise RuntimeError(message)


def val(n: int) -> int:
    """Return the exact two-adic valuation of a positive integer."""
    require(n > 0, 'positive valuation input')
    return (n & -n).bit_length() - 1


def normalize(v: int, H: int) -> tuple[int, int] | None:
    """Find the upward dyadic representative, or report a height exit."""
    b = 1 << H
    if v >= 6 * b:
        return None
    u, a = v, 0
    while u < 3 * b:
        u *= 2
        a += 1
    return u, a


def local(v: int) -> tuple[int, int, int, int, list[int]]:
    """Reconstruct the complete physical path to the next descent state."""
    require(v >= 3 and v % 6 == 3, 'descent state source')
    q = val(v - 1)
    landing = (v - 1) >> q
    s = val(landing + 1)
    t = (landing + 1) >> s
    nxt = 3**s * t
    x = 2 * v // 3 - 1
    physical = [x]
    for expected in [q + 1] + [1] * (s - 1):
        z = 3 * x + 1
        require(val(z) == expected, 'physical exponent')
        x = z >> expected
        physical.append(x)
    require(2 * nxt // 3 - 1 == x and x % 4 == 1, 'physical target')
    require(all(y % 4 == 3 for y in physical[1:-1]), 'no earlier top')
    require((v - 1 + (1 << q)).bit_count() == v.bit_count() - s, 'erasure identity')
    return q, s, t, nxt, physical


def expanded(v: int, H: int) -> Expansion:
    """Check the reset, clocked rows, physical correspondence and exit test."""
    q, s, t, nxt, physical = local(v)
    start = normalize(v, H)
    require(start is not None, 'height contains source')
    u, a = start
    low = u & -u
    raw = u - low + ((u - low) & -(u - low))
    eps = int(raw >= 6 * (1 << H))
    y = raw >> eps
    require(y == (1 << (a + q + s - eps)) * t, 'scaled carry')
    require(3 * (1 << H) <= y < 6 * (1 << H), 'carry normalization')
    rows, nodes = [], [u, y]
    used = eps
    valid = True
    z = y
    for j in range(1, s + 1):
        e = 1 if z < 4 * (1 << H) else 2
        if z % (1 << e):
            valid = False
            break
        z = 3 * z >> e
        used += e
        rows.append(e)
        nodes.append(z)
        require(3 * (1 << H) <= z < 6 * (1 << H), 'bulk in band')
        vv = 3 * (physical[j] + 1) // 2
        normalized_physical = normalize(vv, H)
        if normalized_physical is not None:
            require(normalized_physical[0] == z, 'bulk is physical normalization')
    target = normalize(nxt, H)
    require(valid == (target is not None), 'integrality is exact exit test')
    if valid:
        require(z == target[0], 'target identity')
        require(used == a + q + s - target[1], 'clock identity')
    return {
        'v': v,
        'H': H,
        'q': q,
        's': s,
        'a': a,
        'eps': eps,
        'target': nxt,
        'physical': physical,
        'nodes': nodes,
        'bulk_divisions': rows,
        'valid': valid,
    }


def main() -> int:
    """Run the full finite source domain and exact failure controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    out = {'height_counts': {}, 'collision': [], 'popcount': []}
    for H in range(0, 13):
        b = 1 << H
        fibers = Counter()
        valid = 0
        decisive_length = 1
        while 3 ** (decisive_length // 2) <= 3 * b:
            decisive_length += 1
        for v in range(3, 6 * b, 6):
            r = expanded(v, H)
            valid += r['valid']
            fibers[r['nodes'][1]] += 1
            if r['valid']:
                require(3 ** r['s'] < 6 * b, 'clock bounded by ordinary endpoint')
                require(r['s'] < decisive_length, 'decisive contexts contain reset')
        for y, count in fibers.items():
            require(count <= val(y) ** 2, 'reset fiber bound')
        out['height_counts'][H] = {
            'sources': b,
            'valid': valid,
            'max_reset_fiber': max(fibers.values()),
        }

    for v in (15, 27, 21, 9, 3):
        out['collision'].append(expanded(v, 3))
    require(
        out['collision'][0]['physical'] == [9, 7, 11, 17], 'collision path first block'
    )
    require(out['collision'][0]['nodes'][3] == 36, 'interior alias')
    require(out['collision'][3]['nodes'][0] == 36, 'boundary alias')
    require(out['collision'][0]['nodes'][4] == 27, 'interior chooses homogeneous')
    require(out['collision'][3]['nodes'][1] == 32, 'boundary chooses carry')
    for v in (15, 147):
        _q, _s, _t, nxt, physical = local(v)
        out['popcount'].append(
            {
                'v': v,
                'next': nxt,
                'source_bits': v.bit_count(),
                'target_bits': nxt.bit_count(),
                'physical': physical,
            }
        )
    require(
        out['popcount'][1]['source_bits'] < out['popcount'][1]['target_bits'],
        'bit count increases',
    )
    require(
        out['popcount'][0]['v'] < out['popcount'][0]['next'], 'equal bit count grows'
    )

    require(
        sum(r['sources'] for r in out['height_counts'].values()) == 8191,
        'complete finite source domain',
    )
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * x + offset
            require(
                numerator // (numerator & -numerator) == y, 'ordinary comparison cycle'
            )
    print('8191 normalized sources, reset fibers, actual aliases and controls checked')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
