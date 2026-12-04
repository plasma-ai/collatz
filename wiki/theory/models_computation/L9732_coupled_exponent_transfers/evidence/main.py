"""Exact author checks for L9732 and its linked transfer-limit analysis.

Run from the repository root with uv run --no-sync python <this path>.
The finite domains are explicit below; no cached output or private input is read.
All arithmetic is integer or Fraction. Every check survives python -O.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import gcd

from tools import Checker, evidence_parser

P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
QS = (1, 2, 3, 4, 8, 9, 16, 27)
CHECK = Checker(quiet=True)


def require(name: str, condition: bool) -> None:
    """Record an obligation and stop on failure, including under optimization."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def cycle(word: Sequence[int], p: int = 3, offset: int = 1) -> list[F]:
    """Compute the exact rational fixed cycle of a positive exponent word."""
    slope, intercept = F(1), F(0)
    for a in word:
        slope = p * slope / 2**a
        intercept = (p * intercept + offset) / 2**a
    x = intercept / (1 - slope)
    labels = []
    for a in word:
        labels.append(x)
        x = (p * x + offset) / 2**a
    require('cyclic equation closes', x == labels[0])
    return labels


def canonical(word: Sequence[int]) -> tuple[int, ...]:
    """Return the least cyclic rotation."""
    word = tuple(word)
    return min(word[i:] + word[:i] for i in range(len(word)))


def minimum_checks() -> None:
    """Check the mechanical extremum and specified minimum transfer."""
    cases = transfers = 0
    for n in range(2, 8):
        for total in range((3**n).bit_length(), 2 * n):
            lower = tuple((j + 1) * total // n - j * total // n for j in range(n))
            mechanical = canonical(lower)
            d = 2**total - 3**n
            extremum = sum(
                3 ** (n - 1 - j) * 2 ** ((j * total + n - 1) // n) for j in range(n)
            )
            for cuts in combinations(range(1, total), n - 1):
                starts = (0, *cuts, total)
                w = tuple(starts[j + 1] - starts[j] for j in range(n))
                xs = cycle(w)
                is_mechanical = canonical(w) == mechanical
                require(
                    'minimax and equality classification',
                    max(xs) * d >= extremum
                    and ((max(xs) * d == extremum) == is_mechanical),
                )
                cases += 1
                if is_mechanical:
                    continue
                m, big = min(xs), max(xs)
                j = xs.index(m)
                i = (j - 1) % n
                require('range and incoming exponent', big > 2 * m and w[i] >= 2)
                t = list(w)
                t[i] -= 1
                t[j] += 1
                ys = cycle(t)
                change = -(3 ** (n - 2)) * 2 ** (w[i] - 1)
                require(
                    'minimum transfer identities',
                    (ys[i] - xs[i]) * d == change
                    and ys[j] == 2 * m - F(3 ** (n - 1), d),
                )
                require(
                    'minimum transfer all heights',
                    max(ys) < big
                    and min(ys) > 0
                    and all(ys[k] < xs[k] for k in range(n) if k != j),
                )
                require('single transfer unit modulo D', gcd(abs(change), d) == 1)
                transfers += 1
    print('minimax words', cases, 'minimum transfers', transfers)


def basis(
    word: Sequence[int], p: int = 3, offset: int = 1
) -> tuple[list[F], list[list[int]]]:
    """Construct exact rounding digits from the source conductor residues."""
    xs = cycle(word, p, offset)
    n, d = len(word), 2 ** sum(word) - p ** len(word)
    qs = QS if p == 3 else (1, 2, 5, 4, 8, 25, 16, 125)
    rows = []
    for q in qs:
        residues = [int(x * d) * pow(d, -1, q) % q for x in xs] if q > 1 else [0] * n
        row = []
        for i, a in enumerate(word):
            numerator = p * residues[i] + offset - 2**a * residues[(i + 1) % n]
            require('rounding recurrence integral digit', numerator % q == 0)
            row.append(numerator // q)
        rows.append(row)
    return xs, rows


def selector(
    word: Sequence[int], power: bool = False, p: int = 3, offset: int = 1
) -> tuple[int, Counter[str], tuple[tuple[int, ...], list[F]] | None]:
    """Enumerate the declared finite binary or power-digit kernel domain."""
    xs, rows = basis(word, p, offset)
    n, d = len(word), 2 ** sum(word) - p ** len(word)
    seen, counts = set(), Counter()
    c0s = range(-4, 2) if power else (-1, 0, 1)
    first_strict = None
    for c0 in c0s:
        for rest in product((-1, 0, 1), repeat=7):
            coeff = (c0, *rest)
            digit = tuple(
                sum(c * row[i] for c, row in zip(coeff, rows)) for i in range(n)
            )
            if digit in seen:
                continue
            seen.add(digit)
            if power:
                magnitudes = [-h * offset for h in digit]
                if not all(v > 0 and v & (v - 1) == 0 for v in magnitudes):
                    continue
                degrees = [v.bit_length() - 1 for v in magnitudes]
                t = tuple(word[i] - degrees[i] + degrees[(i + 1) % n] for i in range(n))
            else:
                if set(digit) != {0, 1}:
                    continue
                t = tuple(word[i] + digit[i] - digit[(i + 1) % n] for i in range(n))
            counts['admissible_digits'] += 1
            if min(t) < 1:
                counts['nonpositive'] += 1
                continue
            ys = cycle(t, p, offset)
            weighted = sum(
                p ** (n - 1 - i) * 2 ** sum(word[:i]) * digit[i] for i in range(n)
            )
            u = F(weighted, d)
            us = []
            for a, h in zip(word, digit):
                us.append(u)
                u = (p * u + h) / 2**a
            require('kernel periodicity', u == us[0])
            expected = (
                [-v / 2**a for v, a in zip(us, degrees)]
                if power
                else [F(2**h, 2) * (2 * x - v) for x, v, h in zip(xs, us, digit)]
            )
            require('kernel target identity', ys == expected and sum(t) == sum(word))
            if all(x.denominator == 1 for x in xs):
                require(
                    'ordinary target recovery',
                    all(y > 0 and y.denominator == 1 and y.numerator % 2 for y in ys),
                )
            verdict = (
                'strict'
                if max(ys) < max(xs)
                else 'equal'
                if max(ys) == max(xs)
                else 'higher'
            )
            counts[verdict] += 1
            if verdict == 'strict' and first_strict is None:
                first_strict = (t, ys)
    return len(seen), counts, first_strict


def selector_checks() -> None:
    """Pin finite selector counts and the successful residue-word fixture."""
    profiles = [P * 2 + Q, P * 3 + Q * 2, P * 2 + Q + P * 20 + Q * 3]
    for w in profiles:
        size, counts, _ = selector(w)
        require(
            'finite P/Q binary selector count',
            size == 5103
            and counts
            == Counter(admissible_digits=10, nonpositive=4, higher=4, equal=2),
        )
        size, counts, _ = selector(w, power=True)
        require(
            'finite P/Q power selector count',
            size == 10206
            and counts
            == Counter(admissible_digits=40, nonpositive=27, higher=8, equal=5),
        )
        xs = cycle(w)
        h = [int(w[i - 1] == w[i] == 2) for i in range(len(w))]
        t = tuple(w[i] + h[i] - h[(i + 1) % len(w)] for i in range(len(w)))
        require('source-forced no11 mask increases height', max(cycle(t)) > max(xs))
    w = (1, 2, 1, 2, 3, 2)
    size, counts, first = selector(w)
    require(
        '121232 exact binary repair',
        size == 6561
        and counts == Counter(admissible_digits=8, nonpositive=5, strict=2, higher=1),
    )
    require(
        '121232 pinned target',
        first is not None
        and first[0] == (2, 1, 2, 2, 2, 2)
        and max(first[1]) / max(cycle(w)) == F(481, 625),
    )
    size, counts, _ = selector(w, power=True)
    require(
        '121232 power repair',
        size == 13122
        and counts
        == Counter(admissible_digits=45, nonpositive=32, equal=4, strict=5, higher=4),
    )
    print('binary and power selectors: three P/Q profiles and 121232')


def residue_checks() -> None:
    """Check the finite block domain against the all-word residue proof."""
    blocks = [(1, 2)] + [(3,) + (1, 5) * k + (2,) for k in range(3)]
    checked = high = 0
    for length in range(1, 6):
        for indices in product(range(4), repeat=length):
            w = sum((blocks[j] for j in indices), ())
            if 2 ** sum(w) <= 3 ** len(w) or sum(w) >= 2 * len(w):
                continue
            xs = cycle(w)
            d, n = 2 ** sum(w) - 3 ** len(w), len(w)
            residues = [int(d * x) * pow(d, -1, 9) % 9 for x in xs]
            digits = [
                F(
                    3 * residues[i]
                    - 8
                    + 2 ** w[i] // 2 * (9 - 2 * residues[(i + 1) % n]),
                    9,
                )
                for i in range(n)
            ]
            require('residue binary mask', set(digits) == {0, 1})
            h = list(map(int, digits))
            t = tuple(w[i] + h[i] - h[(i + 1) % n] for i in range(n))
            us = [(11 * x + 9 - 2 * r) / 18 for x, r in zip(xs, residues)]
            ys = [F(2**v, 2) * (2 * x - u) for x, u, v in zip(xs, us, h)]
            require(
                'residue target equations and counts',
                min(t) >= 1 and sum(t) == sum(w) and ys == cycle(t),
            )
            require(
                'selected cuts have proved height witnesses',
                all(not h[i] or w[i] == 1 or w[i - 1] >= 3 for i in range(n)),
            )
            checked += 1
            if min(xs) >= 1:
                require('residue strict full height', max(ys) < max(xs))
                high += 1
    require('residue finite domain counts', checked == 27 and high == 12)
    require('rational boundary is equality', max(cycle((3, 2))) == max(cycle((2, 3))))
    print('residue block words', checked, 'in height domain', high)


@cache
def macro(word: str) -> tuple[int, int, int]:
    """Return normalized P/Q counts and the exact affine numerator."""
    n = total = c = 0
    for ch in word:
        if ch == 'P':
            c *= 3**5
            n += 5
            total += 8
        else:
            c = 3**7 * c + 2**total
            n += 7
            total += 11
    return n, total, c


def valuation3(value: int) -> int | None:
    """Compute the triadic valuation, with None denoting zero input."""
    value = abs(value)
    if not value:
        return None
    count = 0
    while value % 3 == 0:
        value //= 3
        count += 1
    return count


def decode(c: F, n: int, total: int) -> tuple[int, ...] | None:
    """Peel the unique positive exponent word, if it exists."""
    if n <= 0 or total < n or c <= 0 or c.denominator != 1:
        return None
    c, word = int(c), []
    for remaining in range(n - 1, 0, -1):
        diff = c - 3**remaining
        if diff <= 0:
            return None
        a = (diff & -diff).bit_length() - 1
        if a < 1:
            return None
        word.append(a)
        c = diff >> a
    if c != 1 or sum(word) >= total:
        return None
    return (*word, total - sum(word))


def return_test(r: int, s: int, word: str) -> str:
    """Classify a J-state return by its first exact failure."""
    n, total, c = macro(word)
    ar, az = (6 if r % 2 == 0 else 5), (6 if s % 2 == 0 else 5)
    nt, et = n + 3 * (r - s), total + az - ar
    if nt < 1 or et < nt:
        return 'count'
    h = 2048 * c - (2**total - 3**n)
    if word.endswith('P'):
        require('J suffix P valuation', valuation3(h) == 0)
    else:
        v = word[:-1]
        trailing = len(v) - len(v.rstrip('P'))
        require('J suffix Q valuation', valuation3(h) == 5 * trailing + 7)
    ct = F(2) ** (4 - ar)
    ct = ct / 13 * (2**total - 3**nt + F(16628004660076039 * h, 3 ** (3 * s + 19)))
    if ct <= 0:
        return 'sign'
    if ct.denominator != 1:
        return 'integer'
    return 'decoder' if decode(ct, nt, et) is None else 'success'


def return_checks() -> None:
    """Reconstruct both complete finite J-return domains."""
    short = Counter()
    for r in range(8, 21):
        for s in range(8, r + 1):
            for length in range(1, 8):
                for letters in product('PQ', repeat=length):
                    short[return_test(r, s, ''.join(letters))] += 1
    require(
        'complete short J-return domain',
        short == Counter(count=4492, sign=17153, integer=1469),
    )
    suffix = Counter()
    for r in (8, 9, 10, 12, 16, 20):
        for s in range(8, r + 1):
            for h in range((3 * s + 16) // 5, 121):
                for prefix in ('', 'P', 'Q', 'QQ', 'PQ', 'QPQ', 'PQQ', 'QQPQQ'):
                    suffix[return_test(r, s, prefix + 'P' * h + 'Q')] += 1
    require(
        'complete filtered J-return domain',
        suffix == Counter(count=12, sign=21803, decoder=7497),
    )
    print('J return counts', dict(short), dict(suffix))


def controls() -> None:
    """Replay ordinary signed and coefficient-five cycles and rational witnesses."""
    fixtures = [
        (3, -1, (1, 2), 5, 20),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17, 272),
        (5, 1, (1, 1, 5), 13, 416),
        (5, 1, (1, 3, 3), 17, 216),
        (3, 1, (2, 2, 2), 1, 4),
    ]
    for p, offset, word, start, peak in fixtures:
        xs = cycle(word, p, offset)
        require(
            'ordinary control labels and peak',
            xs[0] == start and max(p * x + offset for x in xs) == peak,
        )
        for a, x in zip(word, xs):
            require(
                'control ordinary exact valuation',
                x.denominator == 1
                and x.numerator % 2 == 1
                and (p * x.numerator + offset) % 2 ** (a + 1) == 2**a,
            )
        _, counts, first = selector(word, power=True, p=p, offset=offset)
        if p == 5 and start == 13:
            require(
                'permitted control descent to smaller existing cycle',
                counts['strict'] == 4
                and first is not None
                and set(first[1]) == {17, 27, 43},
            )
        else:
            require(
                'no universal control descent in finite basis', counts['strict'] == 0
            )
    for source, target, x, y, source_max, target_max in [
        (
            (1, 2, 1, 2, 3, 2),
            (1, 1, 1, 1, 2, 5),
            F(1469, 1319),
            F(697, 1319),
            F(14444, 1319),
            F(27980, 1319),
        ),
        (
            (1, 2, 1, 1, 1, 5, 2),
            (1, 1, 2, 1, 1, 2, 5),
            F(4823, 6005),
            F(2707, 6005),
            F(141728, 6005),
            F(107492, 6005),
        ),
    ]:
        xs, ys = cycle(source), cycle(target)
        require(
            'retained decoder height witness',
            xs[0] == x
            and ys[0] == y
            and max(3 * v + 1 for v in xs) == source_max
            and max(3 * v + 1 for v in ys) == target_max,
        )
    ws = [
        tuple((j + 1) * e // n - j * e // n for j in range(n))
        for n, e in ((1000, 1585), (978, 1572))
    ]
    xs, ys = map(cycle, ws)
    require(
        'fixed-debt rational calibration',
        min(ys) > 10
        and max(ys) < max(xs)
        and len(ws[0]) - len(ws[1]) == 22
        and sum(ws[0]) - sum(ws[1]) == 13,
    )
    print('signed, coefficient-five, terminal, decoder-height and debt controls')


def main() -> int:
    """Run every declared finite evidence clause."""
    evidence_parser(__doc__, quick=False).parse_args()
    minimum_checks()
    selector_checks()
    residue_checks()
    return_checks()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
