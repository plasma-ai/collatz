"""Check the exact local quartet minima and affine cycle controls.

From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1138_quartet_local_minima/evidence/main.py
Default and --quick both cover all 5,764,800 nonidentity radius-24
normalized transports, 1,220 one-phase replacements and 279,380 distinct
two-phase neighbors. The raw two-phase tables have 281,826 completions.
Also check the specified paths and 5,000 transported quartets on eight
integer controls. Exact integer/rational arithmetic; Python and tools.
Usually tens of seconds, well below 2 GiB. No files are written.

The canonical word is read from the sibling L1057 evidence asset. All
swaps, phase indices and coverage limits are explicit below. This checks
the finite L1138 statement, not L1136's imported all-weight absence or
its published logarithm premises, and not a uniform cycle supplier.
"""

from __future__ import annotations

import json
from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
ASSET = (
    Path(__file__).resolve().parents[2]
    / 'L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
)
SWAPS = ((155, 147), (149, 145), (185, 135), (154, 183), (184, 173))
FIRST = (156, 157, 169, 170)
SECOND = (12, 61, 84, 303)
CERTIFICATE = (151, 159, 169, 170)


def require(ok: bool, name: str) -> None:
    """Record a required obligation and stop immediately if it fails."""
    if not CHECKER.check(name, bool(ok)):
        raise ArithmeticError(name)


def core(n: int, primes: tuple[int, ...] = (2, 3)) -> int:
    """Remove every factor at the specified primes from an absolute integer."""
    n = abs(n)
    if not n:
        return 0
    if 2 in primes:
        n //= n & -n
    for p in primes:
        if p != 2:
            while n % p == 0:
                n //= p
    return n


def valuation(n: int, p: int) -> int:
    """Compute the additive valuation of a nonzero integer."""
    require(n != 0, 'valuation has nonzero input')
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def interval(value: Fraction, lower: str, upper: str, name: str) -> None:
    """Check a strict interval using exact decimal endpoints."""
    require(Fraction(lower) < value < Fraction(upper), name)


def direct_states(
    word: Sequence[int],
    multiplier: int = 3,
    forcing: int = 1,
) -> tuple[int, list[int]]:
    """Construct each numerator by its defining rotated sum."""
    k = len(word)
    d = 2 ** sum(word) - multiplier**k
    require(d != 0, 'nonzero conductor')
    numerators = []
    for i in range(k):
        ex = 0
        n = 0
        for h in range(k):
            n += forcing * multiplier ** (k - 1 - h) * 2**ex
            ex += word[(i + h) % k]
        numerators.append(n)
    require(
        all(
            2**e * numerators[(i + 1) % k] == multiplier * numerators[i] + forcing * d
            for i, e in enumerate(word)
        ),
        'direct sums satisfy literal recurrence',
    )
    return d, numerators


def transport(
    word: Sequence[int],
    i: int,
    h: int,
    multiplier: int = 3,
    forcing: int = 1,
) -> tuple[int, Fraction, Fraction]:
    """Exact positive coefficient and additive forcing of a segment."""
    start = i if h >= 0 else i + h
    power, boundary = 1, 0
    for t in range(abs(h)):
        boundary = multiplier * boundary + forcing * power
        power *= 2 ** word[(start + t) % len(word)]
    if h >= 0:
        weight = Fraction(power, multiplier**h)
        offset = Fraction(boundary, multiplier**h)
    else:
        weight = Fraction(multiplier ** (-h), power)
        offset = -Fraction(boundary, power)
    return (i + h) % len(word), weight, offset


def check_first(word: Sequence[int], d: int, rs: Sequence[int]) -> None:
    """Exhaust the one-phase and bounded normalized domains for the first trap."""
    n = sum(rs[i] for i in FIRST)
    initial_core = core(n)
    interval(Fraction(n, d), '19912', '19913', 'first quartet ordinary height')
    interval(Fraction(initial_core, d), '1.707214', '1.707215', 'first quartet norm')
    require((valuation(n, 2), valuation(n, 3)) == (4, 6), 'first full valuations')
    require(
        tuple(word[(i - 1) % len(word)] for i in FIRST) == (2, 1, 4, 1),
        'first predecessor exponents',
    )

    one = []
    for slot, i in enumerate(FIRST):
        for j in range(len(word)):
            if j != i:
                ids = tuple(sorted(FIRST[:slot] + FIRST[slot + 1 :] + (j,)))
                one.append((core(n - rs[i] + rs[j]), ids))
    best_one = min(one)
    require(
        len(one) == 1220 and best_one[0] > initial_core,
        'all 1220 one-phase moves strictly raise norm',
    )
    require(best_one[1] == (142, 156, 157, 169), 'least one-phase neighbor')
    interval(Fraction(best_one[0], d), '8.9405', '8.9406', 'least one-phase norm')

    # Construct weighted components directly; the forcing formula is checked
    # separately on each component and on the extremizing quartet.
    lists = []
    denominator = 1
    for i in FIRST:
        rows = []
        for h in range(-24, 25):
            j, weight, boundary = transport(word, i, h)
            component = weight * rs[j]
            require(
                component == rs[i] + d * boundary, 'component retains literal forcing'
            )
            denominator = lcm(denominator, component.denominator)
            rows.append((h, component))
        lists.append(rows)
    require(core(denominator) == 1, 'common denominator is smooth')
    integer_lists = []
    for rows in lists:
        cleared = []
        for h, value in rows:
            value *= denominator
            require(value.denominator == 1, 'weighted component cleared exactly')
            cleared.append((h, value.numerator))
        integer_lists.append(cleared)
    left = [(x + y, h, j) for h, x in integer_lists[0] for j, y in integer_lists[1]]
    right = [(x + y, h, j) for h, x in integer_lists[2] for j, y in integer_lists[3]]
    best = None
    count = 0
    for x, h0, h1 in left:
        for y, h2, h3 in right:
            shifts = h0, h1, h2, h3
            if shifts == (0, 0, 0, 0):
                continue
            count += 1
            entry = core(x + y), shifts
            if best is None or entry < best:
                best = entry
    require(count == 49**4 - 1 == 5764800, 'complete radius-24 transport domain')
    require(
        best is not None and best[0] > initial_core,
        'all normalized moves strictly raise norm',
    )
    require(best[1] == (-16, -15, -18, -15), 'least normalized transport')
    interval(Fraction(best[0], d), '8.978916', '8.978917', 'least normalized norm')
    terms = [transport(word, i, h) for i, h in zip(FIRST, best[1], strict=True)]
    require(tuple(j for j, _, _ in terms) == (140, 142, 151, 155), 'extremizing phases')
    require(
        tuple(w for _, w, _ in terms)
        == (
            Fraction(43046721, 2147483648),
            Fraction(14348907, 134217728),
            Fraction(387420489, 2147483648),
            Fraction(14348907, 16777216),
        ),
        'extremizing smooth coefficients',
    )
    boundary = sum(b for _, _, b in terms)
    require(boundary == Fraction(-4269753, 524288), 'extremizing forcing')
    require(valuation(boundary.numerator, 3) == 6, 'resonance does not suffice')
    print(
        'first quartet: 1220 one-phase moves and 5764800 normalized transports all increase H'
    )


def check_second(d: int, rs: Sequence[int]) -> None:
    """Complete every retained pair and verify the nonmonotone escape."""
    n = sum(rs[i] for i in SECOND)
    initial_core = core(n)
    require((valuation(n, 2), valuation(n, 3)) == (21, 2), 'second full valuations')
    interval(
        Fraction(n, d), '883132749.259336', '883132749.259337', 'second ordinary height'
    )
    interval(Fraction(initial_core, d), '46.790056', '46.790057', 'second norm')
    pairs = [
        (rs[i] + rs[j], i, j)
        for i, j in combinations_with_replacement(range(len(rs)), 2)
    ]
    require(len(pairs) == 46971, 'complete phase pair domain')
    neighbors = {}
    raw = 0
    for kept in combinations(SECOND, 2):
        fixed = sum(rs[i] for i in kept)
        best = None
        for value, i, j in pairs:
            ids = tuple(sorted((*kept, i, j)))
            c = core(fixed + value)
            raw += 1
            if best is None or (c, ids) < best:
                best = c, ids
            if ids in neighbors:
                require(neighbors[ids] == c, 'duplicate pair completions agree')
            neighbors[ids] = c
        require(
            best == (initial_core, SECOND), 'each retained-pair minimum is the original'
        )
    del neighbors[SECOND]
    least = min((c, ids) for ids, c in neighbors.items())
    require(
        raw == 281826 and len(neighbors) == 279380,
        'complete distinct two-phase neighborhood',
    )
    require(
        least[0] > initial_core,
        'every nonidentity two-phase neighbor strictly raises H',
    )
    require(least[1] == (12, 22, 84, 250), 'least two-phase neighbor')
    interval(Fraction(least[0], d), '270.958285', '270.958286', 'least two-phase norm')

    for kept in combinations(least[1], 2):
        fixed = sum(rs[i] for i in kept)
        require(
            min(core(fixed + value) for value, _, _ in pairs) >= d,
            'least first neighbor has no direct Q neighbor',
        )
    bridges = [
        (core(sum(rs[i] for i in kept + added)), tuple(sorted(kept + added)))
        for kept in combinations(SECOND, 2)
        for added in combinations(CERTIFICATE, 2)
    ]
    bridge = min(bridges)
    require(
        len(bridges) == 36 and bridge[1] == (12, 84, 169, 170),
        'best bridge to the specified certificate among 36 candidates',
    )
    require(bridge[1] in neighbors, 'bridge is a legal first exchange')
    interval(
        Fraction(bridge[0], d),
        '4047657.576652',
        '4047657.576653',
        'explicit bridge norm',
    )
    print(
        'second quartet: all 279380 distinct neighbors increase H; explicit nonmonotone escape checked'
    )


def check_controls() -> None:
    """Preserve the exact eight integer controls under normalized transport."""
    cases = (
        (3, 1, (2,)),
        (3, 1, (1,)),
        (3, 1, (1, 2)),
        (3, 1, (1, 1, 1, 2, 1, 1, 4)),
        (3, -1, (1, 2)),
        (3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, (1, 1, 5)),
        (5, 1, (1, 3, 3)),
    )
    seeds = (1, -1, -5, -17, 5, 17, 13, 17)
    checked = 0
    for (p, forcing, word), seed in zip(cases, seeds, strict=True):
        d, rs = direct_states(word, p, forcing)
        xs = [Fraction(r, d) for r in rs]
        require(Fraction(seed) in xs, 'named control seed belongs to the orbit')
        require(
            all(x.denominator == 1 and x.numerator % 2 for x in xs),
            'actual odd integer control states',
        )
        require(
            all(
                valuation(p * x.numerator + forcing, 2) == e
                for x, e in zip(xs, word, strict=True)
            ),
            'exact control branch valuations',
        )
        ids = tuple(j % len(word) for j in range(4))
        for shifts in product(range(-2, 3), repeat=4):
            total = Fraction(0)
            boundary = Fraction(0)
            for i, h in zip(ids, shifts, strict=True):
                j, weight, offset = transport(word, i, h, p, forcing)
                require(weight * xs[j] == xs[i] + offset, 'control normalized identity')
                total += weight * xs[j]
                boundary += offset
            require(
                total == sum(xs[i] for i in ids) + boundary, 'control forcing preserved'
            )
            if total:
                require(
                    core(total.numerator, (2, p)) >= core(total.denominator, (2, p)),
                    'nonzero integer-orbit control norm at least one',
                )
            checked += 1
    require(checked == 5000, 'all eight control domains complete')
    print('controls: eight literal integer cycles, 5000 normalized quartets')


def main() -> int:
    """Run every finite obligation and propagate the checker's exit status."""
    evidence_parser(__doc__).parse_args()
    word = json.loads(ASSET.read_text())
    require(
        all(type(e) is int and e > 0 for e in word), 'positive integral word letters'
    )
    for i, j in SWAPS:
        word[i], word[j] = word[j], word[i]
    k, a = len(word), sum(word)
    require(
        (a, k, sum(e > 1 for e in word)) == (485, 306, 110), 'specified word totals'
    )
    require(gcd(a, k) == 1, 'coprime totals prove word primitive')
    d, rs = direct_states(word)
    require(d > 0 and gcd(d, 6) == 1, 'positive conductor prime to six')
    require(
        all(r > 0 and gcd(r, 6) == 1 for r in rs), 'positive prime-to-six numerators'
    )
    check_first(word, d, rs)
    check_second(d, rs)
    certificate_n = sum(rs[i] for i in CERTIFICATE)
    interval(
        Fraction(core(certificate_n), d), '0.00262698', '0.00262699', 'surviving Q norm'
    )
    require(
        (valuation(certificate_n, 2), valuation(certificate_n, 3)) == (11, 8),
        'full smooth factor of surviving Q',
    )
    require(
        certificate_n > sum(rs[i] for i in FIRST), 'first escape raises ordinary height'
    )
    require(len(set(FIRST) & set(CERTIFICATE)) == 2, 'first escape changes two entries')
    require(
        len({12, 84, 169, 170} & set(CERTIFICATE)) == 2,
        'bridge to Q changes two entries',
    )
    check_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
