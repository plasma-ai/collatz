"""Replay finite non-one return and repayment probes with exact arithmetic.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/evidence/main.py
Normally under a few minutes. The scope is the finite domains, exact witnesses
and affine identities on the owning research pages, not a universal selector.
All inputs are retained here; the local arithmetic helper is the only extra
implementation dependency beyond the repository tools package.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product

from util.arithmetic import (
    OFFSETS,
    decode,
    internal_row,
    native,
    orbit_to,
    ordinary,
    rho,
    source_data,
    source_end,
    source_word,
    take,
    val,
)

from tools import Checker, evidence_parser

P = (0, 2, 2, 1, 0, 2)


def event(y: F, check: Checker) -> tuple[int, int, F]:
    """Check the event formula and its exact domain on the actual target."""
    ell = val(y + 1)
    e = 1 + val(3**ell * (y + 1) / 2**ell - 1)
    word = (1,) * (ell - 1) + (e,)
    yp = (3**ell * (y + 1) - 2**ell) / 2 ** sum(word)
    check.check(
        'complete event is native', ell >= 1 and e >= 2 and take(y, word, check) == yp
    )
    modulus = 2 ** (ell + e)
    residue = 2**ell * pow(3**ell, -1, modulus) * (1 + 2 ** (e - 1)) % modulus
    difference = y + 1 - residue
    check.check(
        'exact event residue domain',
        difference.denominator % 2 == 1 and difference.numerator % modulus == 0,
    )
    return ell, e, yp


def c14_trace(
    labels: tuple[int, ...], count: int, check: Checker
) -> tuple[F, F, F, F, tuple[int, ...]]:
    """Trace one actual source and target, aligned at source block ends."""
    w = F(ordinary(labels))
    y = 14 * w + 1
    p = F(14)
    b = F(1)
    output: tuple[int, ...] = ()
    for s in labels[:count]:
        chunk = []
        for _ in range(s + 2):
            y, e = native(y)
            chunk.append(e)
        w = (3 ** (s + 2) * w + OFFSETS[s]) / 2 ** (s + 4)
        check.check('ordinary source boundary', w.denominator == 1 and w > 0)
        p *= F(2) ** (s + 4 - sum(chunk))
        b = y - p * w
        output = tuple(chunk)
    return p, b, w, y, output


def first_test(check: Checker) -> None:
    """Retain the exact commissioned family and its actual next event."""
    for y in range(1, 10000, 2):
        event(F(y), check)
    for q in (5, 7, 11, 17):
        for n in range(1, 1000, 2):
            event(F(n, q), check)
    for r in range(1, 41):
        family = (2,) * (6 * r + 10) + (0,) + P + (0,) * (2 * r) + (2,) * (r + 1)
        for continuation in product((0, 1, 2), repeat=3):
            p, b, w, y, chunk = c14_trace(family + continuation, len(family), check)
            dn = 5 * (81 ** (r + 1) - 64 ** (r + 1)) // 17
            check.check(
                '1113 row and unpaid phase',
                chunk == (1, 1, 1, 3)
                and p == 14 * 2 ** (3 + 6 * r)
                and b == -F(1 + 7 * dn, 4),
            )
            ell, e, yp = event(y, check)
            exponents = source_word(continuation)
            if ell <= len(exponents):
                a, d = internal_row(exponents[:ell])
                wp = (3**ell * w + d) / 2**a
                divisions = ell - 1 + e
                pp = p * F(2) ** (a - divisions)
                bp = (3**ell * (b + 1) - 2**ell - p * d) / 2**divisions
                check.check('complete internal-cut identity', yp == pp * wp + bp)
    r = 12
    family = (2,) * (6 * r + 10) + (0,) + P + (0,) * (2 * r) + (2,) * (r + 1)
    labels = family + (1,) * 17
    p, b, w, y, _ = c14_trace(labels, len(family), check)
    precision = val(p * w)
    a = 0
    found = False
    for t in range(51):
        en, ey = val(3 * b + 1), val(3 * y + 1)
        remaining = precision - a
        if en >= remaining:
            source_a = sum(source_word((1,) * 17)[: t + 1])
            actual = (
                t,
                en,
                ey,
                remaining,
                source_a,
                a + ey,
                val(p) - 1 + source_a - a - ey,
            )
            check.check(
                'guarded exhaustion counterexample',
                actual == (50, 1, 2, 1, 85, 77, 83) and precision == 76,
            )
            found = True
            break
        check.check('unexhausted shadow', ey == en)
        b, y = (3 * b + 1) / 2**en, (3 * y + 1) / 2**ey
        a += ey
    check.check('exhaustion occurs', found)
    x0 = F(18 * ordinary(labels) + 1)
    x = x0
    multiplier = F(1)
    minimum = F(2)
    for e in source_word(labels):
        check.check('guarded source is native', val(3 * x + 1) == e)
        x = (3 * x + 1) / 2**e
        multiplier *= F(3, 2**e)
        minimum = min(minimum, multiplier)
        check.check('ordinary strict prefix minimum', x.denominator == 1 and x > x0)
    check.check(
        'guard counts and multiplier',
        source_data(labels)[:2] == (500, 786) and minimum == F(81, 64),
    )


def w_family(check: Checker) -> None:
    """Check the variable intercept, actual residue and both next events."""
    for c in range(1, 5):
        for r in range(1, 33):
            for nxt in (0, 1):
                continuation = (nxt,) + (1, 2, 0, 2, 1, 1) * (r + 2)
                prefix = (0,) * c + (2,) * r
                w0 = ordinary(prefix + continuation)
                w = source_end(F(w0), prefix)
                word = (
                    (1, 6, 1, 1, 1)
                    if c == 1
                    else (1, 4, 2) + (2, 2) * (c - 2) + (4, 1, 1, 1)
                )
                word += (1,) * (4 * (r - 1))
                y = take(F(34 * w0 + 3), word, check)
                p, b = F(34, 3) * 4 ** (r - 1), F(10, 3) * 4 ** (r - 1) - 1
                check.check(
                    'W-family actual source divisor',
                    w.denominator == 1 and int(w) % 3 == 2 and y == p * w + b,
                )
                ell, e, yp = event(y, check)
                check.check(
                    'W-family next event',
                    (ell, e) == ((2 * r, 2) if nxt == 1 else (2 * r - 1, 3)),
                )
                a, d = internal_row(source_word(continuation)[:ell])
                wp = (3**ell * w + d) / 2**a
                bp = (3**ell * (b + 1) - 2**ell - p * d) / 2 ** (2 * r + 1)
                check.check(
                    'W-family internal source cut',
                    yp == 17 * F(2) ** (a - 2) * wp / 3 + bp,
                )


def repair_obstructions(check: Checker) -> None:
    """Replay all-length fixed-point obstructions and the actual negative exit."""
    h7 = orbit_to(F(2191, 15), F(49, 5), check)
    check.check(
        'H7 virtual word',
        h7 == (2, 2, 2, 1, 2, 3, 2, 2, 2, 1, 1, 1, 1, 1, 3, 2, 5, 2, 1, 1, 1),
    )
    check.check(
        'H7 unpaid clock',
        (len(h7), sum(h7)) == (21, 38) and 3 * 7 - 5 + 5 * len(h7) - 3 * sum(h7) == 7,
    )
    check.check('virtual period', take(F(49, 5), (3, 1, 1), check) == F(49, 5))
    for h, r, text in (
        (1, 4, '1111121252111'),
        (2, 1, '3111'),
        (3, 3, '2121512111'),
        (4, 2, '2512111'),
    ):
        k, a, d = source_data((1,) * r)
        target_k, target_a = k + 1, a + h - 1
        n = 3 * 2**target_a - 3**target_k + 17 * 2**h * d
        check.check(
            'short complete one-run repair',
            decode(n, target_k, target_a) == tuple(map(int, text)),
        )
    z1 = orbit_to(F(17, 45), F(49, 5), check)
    check.check(
        'Z1 clock obstruction',
        z1 == (5, 1, 1, 1, 2, 1, 1, 1) and -10 + 5 * len(z1) - 3 * sum(z1) == -9,
    )

    prefix = (0,) + (2,) * 4 + (0,) * 10
    labels = prefix + (2,) * 4 + (1, 1, 2, 0, 1)
    w0 = ordinary(labels)
    sx = take(F(18 * w0 + 1), source_word(labels), check)
    check.check('ordinary negative-exit source', sx.denominator == 1 and sx > 0)
    w = source_end(F(w0), prefix)
    word = (1, 6, 1, 1, 1) + (1,) * 18 + (3,) + orbit_to(F(911), F(1), check) + (2,)
    y = take(F(34 * w0 + 3), word, check)
    check.check('ordinary H7 entry', y == F(17 * 2**7, 3) * w + 1)
    virtual = (*orbit_to(-F(637, 3), -F(7), check), 2, 1, 2)
    check.check('negative virtual counts', (len(virtual), sum(virtual)) == (17, 32))
    actual = (*virtual[:-1], 4)
    check.check(
        'native negative-exit word', actual == tuple(map(int, '22211212214313214'))
    )
    y = take(y, actual, check)
    w = source_end(w, (2,) * 4)
    check.check(
        'actual exit residue and chart',
        w.denominator == 1 and int(w) % 32 == 13 and y == (17 * w - 5) / 8,
    )
    check.check(
        'virtual endpoint is even',
        ((17 * w - 5) / 2).denominator == 1 and val((17 * w - 5) / 2) == 2,
    )

    survivors = []
    for cuts in combinations(range(1, 6), 3):
        boundaries = (0, *cuts, 6)
        v = tuple(boundaries[i + 1] - boundaries[i] for i in range(4))
        p = F(rho(v) + 17, 5)
        if p.denominator == 1:
            survivors.append((v, int(p)))
    check.check(
        'stationary centered classification',
        survivors == [((1, 1, 2, 2), 18), ((2, 1, 1, 2), 24), ((2, 2, 1, 1), 32)],
    )
    check.check('source-11 offset', source_data((1, 1)) == (6, 10, 59))
    for _, p in survivors:
        v = decode(5 + p, 3, 5)
        check.check('stationary source-one output', v is not None and max(v) <= 2)
        check.check(
            'stationary source-11 output',
            v is not None and decode(295 + 59 * p, 6, 10) == v * 2,
        )


def rational_period(check: Checker) -> None:
    """Check the exact primitive-period warning, with no finite nonreturn claim."""
    labels = (0, 0) + (2,) * 5 + (1, 1)
    k, a, d = source_data(labels)
    w = F(d, 2**a - 3**k)
    source = source_word(labels)
    check.check(
        'source primitive counts',
        (k, a) == (30, 48)
        and all(source != source[:p] * (k // p) for p in range(1, k) if k % p == 0),
    )
    check.check(
        'positive rational source closes',
        w > 0 and take(18 * w + 1, source, check) == 18 * w + 1,
    )
    y = 34 * w + 3
    seen: dict[F, int] = {}
    exponents = []
    for _ in range(500):
        if y in seen:
            break
        seen[y] = len(exponents)
        y, e = native(y)
        exponents.append(e)
    check.check('target repeats within witness bound', y in seen)
    if y not in seen:
        return
    preperiod = seen[y]
    period = exponents[preperiod:]
    check.check(
        'primitive target period counts',
        (preperiod, len(period), sum(period), sum(e > 1 for e in period))
        == (66, 150, 240, 45),
    )
    check.check(
        'larger original first rank', sum(period) - len(period) == 5 * (a - k) > a - k
    )


def finite_suffixes(check: Checker) -> None:
    """Exact finite failures of complete suffix equations, not a dictionary test."""
    hits_u = []
    hits_z = []
    counts = [0, 0, 0, 0]
    for length in range(1, 11):
        for labels in product((0, 1, 2), repeat=length):
            k, a, d = source_data(labels)
            for c in range(1, 5):
                if (
                    length <= 9
                    and decode(3 * 2 ** (a - 1) + 17 * d, k + 2 * c, a - 1) is not None
                ):
                    hits_u.append((c, labels))
                if labels[0] and labels[-1] and 2 ** (a + 4 * c) > 3 ** (k + 2 * c):
                    counts[c - 1] += 1
                    if decode(17 * d, k + 2 * c, a + 4 * c) is not None:
                        hits_z.append((c, labels))
    check.check('finite Z-to-U suffix failure', not hits_u)
    check.check(
        'finite Z self-return failure',
        not hits_z and counts == [38182, 39230, 39353, 39365],
    )
    hits_ones = []
    for c in range(1, 17):
        for r in range(1, 129):
            k, a, d = source_data((1,) * r)
            if decode(17 * d, k + 2 * c, a + 4 * c) is not None:
                hits_ones.append((c, r))
    check.check('finite Z one-run self-return failure', not hits_ones)


def calibrations(check: Checker) -> None:
    """Keep the finite fourteen repair and the exact fixture/lift scope."""
    states = {'C': (0, 0, 1), 'F': (1, 0, 3), 'G': (1, 1, 7), 'I': (3, 0, 5)}
    for left, s, text, right in (
        ('C', 2, '1211', 'F'),
        ('F', 2, '1131', 'F'),
        ('F', 1, '1112', 'G'),
        ('G', 1, '12', 'I'),
        ('I', 1, '521', 'C'),
        ('C', 1, '113', 'C'),
        ('C', 0, '22', 'C'),
    ):
        h, j, b = states[left]
        hp, jp, bp = states[right]
        word = tuple(map(int, text))
        check.check(
            'fourteen repair clocks',
            (len(word), sum(word)) == (s + 2 + jp - j, s + 4 + h - hp),
        )
        check.check(
            'fourteen repair numerator',
            rho(word)
            == 2 ** sum(word) * bp
            - 3 ** len(word) * b
            + 14 * F(2) ** h * F(3) ** jp * OFFSETS[s],
        )
    s2 = (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1)
    v7 = (1, 1, 1, 2, 2, 0, 1, 1, 2, 2, 1, 1, 2, 2, 1, 2, 2)
    for labels, expected in ((s2, [2, 3, 6, 7, 14]), (v7, [])):
        cuts = []
        for i in range(len(labels)):
            k, a, d = source_data(labels[i:] + labels[:i])
            y0 = 14 * F(d, 2**a - 3**k) + 1
            y = y0
            for _ in range(k):
                y, _ = native(y)
            if y == y0:
                cuts.append(i)
        check.check('S2/V7 literal calibration', cuts == expected)
    for r in (1, 2, 3, 4, 8, 16, 32):
        labels = (2,) * (6 * r + 10) + (0,) + P + (0,) * (2 * r) + (2,) * (r + 1)
        w = F(ordinary(labels))
        n = 108 * int(w) + 5
        remainder = (n - 7) % 14
        if remainder > 7:
            remainder -= 14
        y = F(n - remainder, 7)
        check.check(
            'nearest odd initial lift',
            y.denominator == 1 and int(y) % 2 == 1 and abs(remainder) <= 6,
        )
        escaped = False
        for s in labels[:2]:
            for _ in range(s + 2):
                y, _ = native(y)
            w = (3 ** (s + 2) * w + OFFSETS[s]) / 2 ** (s + 4)
            escaped |= abs(108 * w + 5 - 7 * y) > 6
        check.check('nearest-odd error box fails promptly', escaped)


def main() -> int:
    """Run all retained probes; optimized Python must preserve every check."""
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--seed-exhaustive', action='store_true')
    args = parser.parse_args()
    check = Checker(quiet=True)
    first_test(check)
    w_family(check)
    repair_obstructions(check)
    rational_period(check)
    finite_suffixes(check)
    calibrations(check)
    from util import (
        minimum_cells,
        mixed_returns,
        profile_checks,
        r_return_checks,
        seam_returns,
        selection_checks,
        suffix_u,
        suffix_z,
    )
    from util.extension_support import CHECK

    selection_checks.run()
    mixed_returns.run()
    seam_returns.run()
    profile_checks.run()
    r_return_checks.run()
    minimum_cells.run()
    suffix_u.run()
    suffix_z.run()
    check.check('complete conductor and coupled-return evidence', CHECK.finish() == 0)
    from util import clock_checks, return_order_checks
    from util.order_witnesses import CHECK as ORDER_CHECK

    return_order_checks.run()
    clock_checks.run()
    check.check('paired order and corrected clock evidence', ORDER_CHECK.finish() == 0)
    from util import seed_checks

    seed_checks.run(check, exhaustive=args.seed_exhaustive)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
