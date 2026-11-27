"""Reconstruct ordinary paths of arbitrary prescribed finite continuation.

Exact CRT recipes for M through 100, all literal return guards, disjointness,
small-height final-row and bit-count identities, gap and sign controls.
Integer/Fraction arithmetic only; no cached output or external inputs.
"""

from __future__ import annotations

from fractions import Fraction
from typing import TypedDict

from tools import Checker, evidence_parser


class ReturnRow(TypedDict):
    """Literal ordinary return with its complete homogeneous expansion."""

    H: int
    z: int
    h: int
    q: int
    s: int
    t: int
    Y: int
    target: int
    target_h: int
    bulk: list[int]
    word: str
    popdiff: int


CHECK = Checker(quiet=True)


def v2(x: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    return (x & -x).bit_length() - 1


def chk(cond: bool, *data: object) -> None:
    """Retain active checks under optimization and print a failed witness."""
    CHECK.check('exact clock or path identity', cond)
    if not cond:
        raise RuntimeError(data)


def decode(z: int, H: int) -> ReturnRow | None:
    """Decode one legal odd-terminal W return, rejecting missing guards."""
    b = 1 << H
    if z % 18 != 9 or 2 * z < 6 * b + 3 or 2 * z > 9 * b:
        return None
    q = v2(z - 1)
    ell = (z - 1) >> q
    s = v2(ell + 1)
    if s < 2 or ell < 3:
        return None
    t = (ell + 1) >> s
    zp = 3**s * t
    if zp % 18 != 9 or 2 * zp < 6 * b + 3 or 2 * zp > 9 * b:
        return None
    Y = z - 1 + (1 << q)
    u = Y
    bulk = [u]
    letters = []
    ds = 0
    for _ in range(s):
        e = 1 if u < 4 * b else 2
        chk(u % (1 << e) == 0, H, z, u)
        letters.append('U' if e == 1 else 'D')
        ds += e - 1
        u = 3 * u >> e
        chk(3 * b <= u < 6 * b, H, z, u)
        bulk.append(u)
    chk(u == zp and ds == q, H, z, zp, u, ds, q)
    chk(all(u % 4 == 0 for u in bulk[:-1]), H, z, bulk)
    chk(letters[-1] == 'D', H, z, letters)
    chk(z.bit_count() - Y.bit_count() == s, H, z, Y, s)
    return {
        'H': H,
        'z': z,
        'h': 4 * z // 9 - 1,
        'q': q,
        's': s,
        't': t,
        'Y': Y,
        'target': zp,
        'target_h': 4 * zp // 9 - 1,
        'bulk': bulk,
        'word': ''.join(letters),
        'popdiff': zp.bit_count() - z.bit_count(),
    }


def all_returns(H: int) -> dict[int, ReturnRow]:
    """Enumerate exactly the stated finite height for diagnostic checks."""
    b = 1 << H
    lo = (6 * b + 4) // 2
    hi = 9 * b // 2
    lo += (9 - lo) % 18
    out = {}
    for z in range(lo, hi + 1, 18):
        row = decode(z, H)
        if row is not None:
            out[z] = row
    return out


LETTERS = {'P': (9, 9, 3, 1, 2), 'R': (27, 81, 5, 2, 3)}


def coarse_word(beta: Fraction, length: int) -> tuple[str, list[Fraction]]:
    """Select a strict-interior rational coarse itinerary of finite length."""
    out = []
    values = [beta]
    for _ in range(length):
        letter = 'P' if beta < 4 else 'R'
        a, _b, d, _q, _s = LETTERS[letter]
        beta *= Fraction(a, 1 << d)
        chk(Fraction(3) < beta < Fraction(9, 2), letter, beta)
        out.append(letter)
        values.append(beta)
    return ''.join(out), values


def source_residue(word: str) -> tuple[int, int]:
    """Compute the exact ordinary source residue by backwards affine rows."""
    r, modulus = 1, 2
    for letter in reversed(word):
        a, b, d, _q, _s = LETTERS[letter]
        modulus <<= d
        r = ((1 << d) * r - b) * pow(a, -1, modulus) % modulus
    return r, modulus


def crt_two(r: int, modulus: int, residue81: int) -> int:
    """Join a power-of-two residue to a prescribed residue modulo 81."""
    return r + modulus * ((residue81 - r) * pow(modulus, -1, 81) % 81)


def hole(x: int, b: int) -> bool:
    """Test the literal physical hole predicate."""
    return b <= x < 2 * b and v2(3 * x + 1) == 1 and 3 * x + 1 >= 4 * b


def literal(row: ReturnRow) -> None:
    """Check every physical valuation and every first-return guard."""
    H = row['H']
    b = 1 << H
    x = row['h']
    path = [x]
    expected = [1, row['q'] + 1] + [1] * (row['s'] - 2)
    chk(hole(x, b), row)
    for e in expected:
        y = 3 * x + 1
        chk(v2(y) == e, H, x, e, v2(y))
        x = y >> e
        path.append(x)
    chk(x == row['target_h'] and hole(x, b), row, path)
    chk(2 * b <= path[1] < 3 * b, row, path)
    chk(all(x < 2 * b for x in path[2:]), row, path)
    chk(all(not hole(x, b) for x in path[2:-1]), row, path)


def realize(start: int, H: int, word: str) -> list[ReturnRow] | None:
    """Realize a requested finite coarse word as an ordinary path."""
    out = []
    z = start
    for letter in word:
        row = decode(z, H)
        if row is None or (row['q'], row['s']) != LETTERS[letter][3:]:
            return None
        literal(row)
        out.append(row)
        z = row['target']
    return out


def vertices(rows: list[ReturnRow]) -> list[int]:
    """Collect every expanded position once, including the final endpoint."""
    return (
        [row['z'] for row in rows]
        + [u for row in rows for u in row['bulk'][:-1]]
        + [rows[-1]['target']]
    )


def construct(M: int) -> dict[str, object]:
    """Construct the two disjoint post-cut paths for one prescribed M."""
    wordA, _ = coarse_word(Fraction(3), M)
    wordC, _ = coarse_word(Fraction(9, 2), M)
    rA, mA = source_residue(wordA)
    rC, mC = source_residue(wordC)
    a = crt_two(rA * pow(3, -1, mA) % mA, mA, 53)
    c = crt_two(-rC * pow(9, -1, mC) % mC, mC, 14)
    # Make the inner affine perturbation safely negative throughout the
    # chosen finite word. This keeps equal leading homogeneous values apart.
    c += 81 * mC * (1 << M)
    chk(a > 0 and c > 0 and a % 2 and c % 2 and a % 81 == 53 and c % 81 == 14, a, c)
    H = 54 * (
        (max(a.bit_length(), c.bit_length(), mA.bit_length(), mC.bit_length()) + 55)
        // 54
    )
    while True:
        b = 1 << H
        ZA = 32 * (b + a) // 9 - 3
        ZC = 32 * (b - 2 * c) // 9 - 3
        firstA = decode(ZA, H)
        firstC = decode(ZC, H)
        restA = realize(3 * b + 3 * a, H, wordA)
        restC = realize(9 * b // 2 - 9 * c, H, wordC)
        if (
            firstA is not None
            and firstC is not None
            and restA is not None
            and restC is not None
        ):
            chk(
                (firstA['q'], firstA['s']) == (2, 3)
                and (firstC['q'], firstC['s']) == (2, 4),
                H,
                M,
            )
            rowsA = [firstA, *restA]
            rowsC = [firstC, *restC]
            va, vc = vertices(rowsA), vertices(rowsC)
            if (
                len(set(va)) == len(va)
                and len(set(vc)) == len(vc)
                and set(va).isdisjoint(vc)
            ):
                break
        H += 54
        chk(H < 10000, M, H)
    literal(firstA)
    literal(firstC)
    chk(firstA['bulk'][2] == 4 * b + 4 * a and firstC['bulk'][2] == 4 * b - 8 * c, H, M)
    chk(firstA['word'] == 'UDD' and firstC['word'] == 'UDUD', H, M)
    chk(firstA['bulk'][3] == 3 * b + 3 * a, H, M)
    chk(
        firstC['bulk'][3] == 6 * b - 12 * c and firstC['bulk'][4] == 9 * b // 2 - 9 * c,
        H,
        M,
    )
    return {
        'M': M,
        'H': H,
        'a': str(a),
        'c': str(c),
        'wordA': wordA,
        'wordC': wordC,
        'outer_source': str(ZA),
        'inner_source': str(ZC),
        'cut_upper': str(4 * b + 4 * a),
        'cut_lower': str(4 * b - 8 * c),
        'disjoint_vertex_counts': [len(va), len(vc)],
        'outer_returns': [
            [str(r['z']), r['q'], r['s'], str(r['target'])] for r in rowsA
        ],
        'inner_returns': [
            [str(r['z']), r['q'], r['s'], str(r['target'])] for r in rowsC
        ],
    }


def main() -> int:
    """Recompute all witnesses, finite identities and comparison controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    total = 0
    for H in range(4, 16):
        rows = all_returns(H)
        total += len(rows)
        for row in rows.values():
            literal(row)
    print(f'{total} ordinary small-height W returns checked')
    for M, expected_H in (
        (1, 54),
        (2, 54),
        (5, 54),
        (10, 108),
        (25, 162),
        (50, 270),
        (100, 540),
    ):
        result = construct(M)
        chk(result['H'] == expected_H, 'constructive height', result)
        if M == 100:
            chk(result['disjoint_vertex_counts'] == [345, 347], 'largest witness')
        print(
            f'M={M}, H={result["H"]}: disjoint vertex counts {result["disjoint_vertex_counts"]}'
        )
    for H, z, target, difference in (
        (7, 423, 477, 1),
        (7, 477, 405, -2),
        (9, 1719, 1935, 0),
    ):
        row = decode(z, H)
        chk(
            row is not None
            and row['target'] == target
            and row['popdiff'] == difference,
            'both popcount signs and zero',
        )
    # Exact valuation cancellation and separate-cut laws. These finite tests
    # are diagnostic; the universal identities are proved on the owning page.
    for u in range(4, 256, 4):
        for z in range(3, u, 2):
            d = u - z
            p, a, q = v2(u), v2(d + 1), v2(z - 1)
            if p > a:
                predicted = a
            elif p < a:
                predicted = p
            else:
                predicted = p + v2((u >> p) - ((d + 1) >> p))
            chk(predicted == q, 'valuation law', u, z)
            gap = d + 1 - (1 << q)
            chk(gap == u - (z - 1 + (1 << q)), 'reset gap')
            chk(p == a or gap >= 0, 'only a tie can overtake')
    for H in range(2, 8):
        b = 1 << H
        for u in range(4 * b, 6 * b, 4):
            for v in range(3 * b, 4 * b, 2):
                fu, fv = 3 * u // 4, 3 * v // 2
                chk(4 * (fu - fv) == 3 * (u - 2 * v) < 0, 'cut reverses order')
                chk(2 * (2 * fu - fv) == 3 * (u - v) > 0, 'lifted order')
    for H, z, expected in ((7, 405, -1), (10, 3519, 1)):
        q = v2(z - 1)
        s0 = v2(((z - 1) >> q) + 1)
        u = z - 1 + (1 << q)
        s = d = 0
        while u % 2 == 0:
            exponent = 1 if u < 4 * (1 << H) else 2
            chk(u % (1 << exponent) == 0, 'guard-defect integrality')
            u = 3 * u >> exponent
            s += 1
            d += exponent - 1
        chk(s0 - s == d - q == expected, 'both guard-defect signs')
    # The actual shadow example has U, D, carry operations in that order.
    chk(
        3 * 8 // 2 == 12 and 3 * 12 // 4 == 9 and 9 + 1 - (1 << v2(10)) == 8,
        'shadow 8,12,9 cycle',
    )
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * x + offset
            chk(numerator // (numerator & -numerator) == y, 'ordinary comparison cycle')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
