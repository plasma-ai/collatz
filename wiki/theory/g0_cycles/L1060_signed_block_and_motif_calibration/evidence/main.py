"""Exact finite proof remainders and signed witnesses for L1060.

The infinite cutoffs use the companion proof and L328's disclosed
published-source qualification. All inputs below are generated exactly.
No gcd, reduced-denominator residue, floating point or cached output
enters the selector. Run from the repository root with uv run --no-sync.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Record an optimization-safe exact obligation."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def rotations(
    word: list[int], multiplier: int = 3, offset: int = 1
) -> tuple[int, list[int]]:
    """Compute the full conductor and all rotated numerators."""
    r = a = 0
    for e in word:
        r = multiplier * r + offset * 2**a
        a += e
    delta = 2**a - multiplier ** len(word)
    require(delta != 0, 'nonzero conductor')
    rs = [r]
    for e in word[:-1]:
        n = multiplier * rs[-1] + offset * delta
        require(n % 2**e == 0, 'exact rotation')
        rs.append(n // 2**e)
    require(multiplier * rs[-1] + offset * delta == rs[0] * 2 ** word[-1], 'closure')
    require(all(n % 2 for n in rs), 'odd rotation numerators')
    return (delta, rs)


def coordinates(
    blocks: list[tuple[int, int]],
) -> tuple[list[int], int, list[int], list[int]]:
    """Build the extended list of odd rotation and block numerators."""
    word = [e for k, ell in blocks for e in [1] * (k - 1) + [ell + 1]]
    delta, rs = rotations(word)
    aa, start = ([], 0)
    for k, _ in blocks:
        require((rs[start] + delta) % 2**k == 0, 'exact block quotient')
        aa.append((rs[start] + delta) // 2**k)
        start += k
    require(all(n % 2 for n in aa), 'odd block numerators')
    return (word, delta, rs, aa)


def certificate(
    values: list[int], delta: int, max_support: int
) -> tuple[list[tuple[int, int]], int] | None:
    """Search the finite odd-support sign patterns exactly."""
    for support in range(1, min(max_support, len(values)) + 1, 2):
        for ids in combinations(range(len(values)), support):
            for tail in product((-1, 1), repeat=support - 1):
                signs = (1, *tail)
                n = sum((values[i] * s for i, s in zip(ids, signs)))
                if abs(n) < delta:
                    require(n % 2 == 1 and n != 0, 'odd nonzero residual')
                    return (list(zip(ids, signs)), n)
    return None


def small_blocks() -> None:
    """Check the complete analytic-cutoff remainder and its witnesses."""
    require(2**1000 > 1080**10 * 100**133, 'one-block tail base')
    require(2**10 * 100**133 > 101**133, 'one-block tail ratio')
    require(2**16000 > 2160**130 * 320**1729, 'two-block tail base')
    require(2**50 * 320**1729 > 321**1729, 'two-block tail ratio')
    counts, exceptions, cells = ({1: 0, 2: 0}, [], [])
    for m, cutoff in ((1, 100), (2, 320)):
        for k_total in range(m, cutoff):
            b = (3**k_total).bit_length()
            for a in range(b, b + m):
                delta = 2**a - 3**k_total
                if m == 1 and delta * 2**k_total >= 2**a:
                    continue
                if m == 2 and delta**13 * 2 ** (5 * k_total) >= 2 ** (13 * (a + 1)):
                    continue
                ell_total = a - k_total
                if ell_total < m:
                    continue
                if m == 2:
                    cells.append((k_total, a))
                splits = (
                    [[(k_total, ell_total)]]
                    if m == 1
                    else (
                        [(k, ell), (k_total - k, ell_total - ell)]
                        for k in range(1, k_total)
                        for ell in range(1, ell_total)
                    )
                )
                for blocks in splits:
                    counts[m] += 1
                    word, d, rs, aa = coordinates(blocks)
                    require(d == delta, 'split totals')
                    values = rs + aa
                    if min(values) < d:
                        require(0 < min(values) < d, 'singleton certificate')
                    elif all(e == 2 for e in word):
                        require(all(v == d for v in values), 'trivial power')
                    else:
                        cert = certificate(values, d, 5)
                        require(cert is not None, 'finite remainder signed certificate')
                        exceptions.append(tuple(blocks))
    require(counts == {1: 1, 2: 132}, 'complete split counts')
    require(
        cells
        == [
            (2, 4),
            (2, 5),
            (3, 5),
            (3, 6),
            (4, 7),
            (4, 8),
            (5, 8),
            (5, 9),
            (6, 10),
            (8, 13),
            (10, 16),
        ],
        'complete cell list',
    )
    rows = [
        ([(1, 1), (2, 1)], [(0, 1), (1, -1), (4, -1)], F(-1, 5)),
        ([(1, 1), (4, 2)], [(0, 1), (1, 1), (3, -1)], F(1, 13)),
        ([(1, 2), (4, 1)], [(1, 1), (3, -1), (5, 1)], F(7, 13)),
        ([(2, 1), (3, 2)], [(0, 1), (2, -1), (6, 1)], F(-1, 13)),
        ([(2, 2), (3, 1)], [(0, 1), (1, -1), (2, -1), (4, 1), (5, -1)], F(-9, 13)),
    ]
    expected = {tuple(bl) for bl, _, _ in rows} | {
        tuple(reversed(bl)) for bl, _, _ in rows
    }
    require(
        set(exceptions) == expected and len(exceptions) == 10,
        'complete nonsingleton exceptions',
    )
    for blocks, selected, value in rows:
        _, delta, rs, aa = coordinates(blocks)
        values = rs + aa
        n = sum((sign * values[i] for i, sign in selected))
        require(
            F(n, delta) == value and 0 < abs(n) < delta and n % 2,
            'displayed small-block certificate',
        )
    print('Complete small-block remainder: 1 one-block and 132 two-block splits')


def motifs() -> None:
    """Check all motif cells remaining after the proved tail bound."""
    require(2**1600 > 1080**10 * 2**15 * 1600**133, 'motif tail base')
    require(2 * 1600**133 > 1601**133, 'motif tail ratio')
    for h in (1, 2, 3):
        require(F(3, 2 ** (h + 2) - 3**h) < 1, 'q=0 singleton for every p')
    checked, exceptions = (0, set())
    rows = {
        (3, 3, 1): ([(0, 1), (2, -1), (4, 1)], F(341, 6487)),
        (3, 5, 2): ([(0, 1), (14, -1), (20, 1)], F(-260205, 5077565)),
        (3, 12, 5): (
            [(0, 1), (8, -1), (11, 1)],
            F(-328327107033980573, 420491770248316829),
        ),
    }
    for k in range(1, 1600):
        a = (3**k).bit_length()
        if (a - k) % 2:
            continue
        p = (a - k) // 2
        if p < 1:
            continue
        for h in (1, 2, 3):
            q = k - h * p
            if q < 1:
                continue
            checked += 1
            x, y = (2 ** (h + 2), 3**h)
            delta = 2**a - 3**k
            require((x**p - y**p) % (x - y) == 0, 'exact geometric sum')
            numerator = 3 * ((x**p - y**p) // (x - y))
            if numerator < delta:
                require(numerator > 0 and numerator % 2, 'motif singleton')
                continue
            exceptions.add((h, p, q))
            require((h, p, q) in rows, 'only displayed motif exceptions')
            word, d, rs, aa = coordinates([(h + q, 2)] + [(h, 2)] * (p - 1))
            require(len(word) == k and sum(word) == a and (d == delta), 'motif totals')
            require(aa[0] == numerator, 'long quotient formula')
            selected, value = rows[h, p, q]
            values = rs + aa
            n = sum((sign * values[i] for i, sign in selected))
            require(
                F(n, delta) == value and n % 2 and (0 < abs(n) < delta),
                'displayed motif certificate',
            )
    require(checked == 2394 and exceptions == set(rows), 'complete motif remainder')
    print('Complete motif remainder: 2394 cells, three nonsingleton witnesses')


def controls() -> None:
    """Preserve all actual sign and multiplier control cycles."""
    cases = [
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
    ]
    for multiplier, offset, word, start in cases:
        delta, rs = rotations(word, multiplier, offset)
        values = [F(n, delta) for n in rs]
        require(
            values[0] == start
            and all(v.denominator == 1 and v.numerator % 2 for v in values),
            'actual integer control cycle',
        )
        for support in range(1, len(values) + 1, 2):
            for ids in combinations(range(len(values)), support):
                for signs in product((-1, 1), repeat=support):
                    require(
                        abs(sum((values[i] * s for i, s in zip(ids, signs)))) >= 1,
                        'control signed soundness',
                    )
        if multiplier == 3:
            require(delta < 0, 'sign controls fail positive conductor')
    delta, rs = rotations([1, 2, 2])
    require(
        [F(n, delta) for n in rs] == [F(23, 5), F(37, 5), F(29, 5)],
        'raw-list counterexample',
    )
    require(certificate(rs, delta, 3) is None, 'raw-list coverage is not inferred')


def main() -> int:
    """Run the complete finite proof remainders and controls."""
    evidence_parser('Exact author evidence for L1060.', quick=False).parse_args()
    small_blocks()
    motifs()
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
