"""Exact evidence for the guarded integral rotation-and-carry expansion.

Reconstructs 100 deep ordinary paths, all W paths at H=4,...,15, both
unequal-division rational returns, the nested ordinary carry witness,
the missing-count-guard segment and four comparison-map cycles.
No cached outputs or external inputs; exact arithmetic, runtime seconds.
The proof supplies the uniform construction and distinctness argument.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def v2(x: int | Fraction) -> int:
    """Compute the exact two-adic valuation of a nonzero rational."""
    x = Fraction(x)
    return (
        (abs(x.numerator) & -abs(x.numerator)).bit_length()
        - 1
        - ((x.denominator & -x.denominator).bit_length() - 1)
    )


def row(x: Fraction) -> tuple[Fraction, int]:
    """Apply one physical odd step and retain its exact exponent."""
    z = 3 * x + 1
    e = v2(z)
    return (z / 2**e, e)


def hole(x: Fraction, b: int) -> bool:
    """Test the literal hole conditions, including the exact exponent."""
    return b <= x < 2 * b and v2(3 * x + 1) == 1 and (3 * x + 1 >= 4 * b)


def expand(h: int | Fraction, k: int, r: int, H: int) -> dict[str, object]:
    """Check a complete physical return and every normalized auxiliary row."""
    b = 2**H
    h = Fraction(h)
    q, s = (k - 1, r + 2)
    x = (9 * h + 5) / 4
    physical = [h]
    current = h
    for expected in [1, k] + [1] * r:
        current, e = row(current)
        CHECKER.check('e == expected', e == expected)
        physical.append(current)
    y = physical[-1]
    CHECKER.check('hole(h, b) and hole(y, b)', hole(h, b) and hole(y, b))
    CHECKER.check('2 * b <= physical[1] < 4 * b', 2 * b <= physical[1] < 4 * b)
    CHECKER.check(
        'all((p < 2 * b for p in physical[2:]))', all(p < 2 * b for p in physical[2:])
    )
    CHECKER.check(
        'all((not hole(p, b) for p in physical[2:-1]))',
        all(not hole(p, b) for p in physical[2:-1]),
    )
    landing = physical[2]
    CHECKER.check('landing >= 3', landing >= 3)
    CHECKER.check(
        'x == 2 ** q * landing and v2(x) == q', x == 2**q * landing and v2(x) == q
    )
    Y = x + 2**q
    Z = 9 * (y + 1) / 4
    t = (landing + 1) / 2**s
    CHECKER.check(
        'Y == 2 ** (q + s) * t and Z == 3 ** s * t',
        2 ** (q + s) * t == Y and 3**s * t == Z,
    )
    CHECKER.check(
        '3 * b <= x < 6 * b and 3 * b <= Y < 6 * b and (3 * b <= Z < 6 * b)',
        3 * b <= x < 6 * b and 3 * b <= Y < 6 * b and (3 * b <= Z < 6 * b),
    )
    u = Y
    bulk = [u]
    letters = []
    consumed = 0
    for _ in range(s):
        e = 1 if u < 4 * b else 2
        letters.append('U' if e == 1 else 'D')
        consumed += e
        u = 3 * u / 2**e
        CHECKER.check('3 * b <= u < 6 * b', 3 * b <= u < 6 * b)
        bulk.append(u)
    CHECKER.check(
        'consumed == q + s and bulk[-1] == Z', consumed == q + s and bulk[-1] == Z
    )
    CHECKER.check('len(set(bulk)) == len(bulk)', len(set(bulk)) == len(bulk))
    if h.denominator == 1:
        CHECKER.check(
            'all((p.denominator == 1 for p in physical + bulk + [x, Z - 1]))',
            all(p.denominator == 1 for p in physical + bulk + [x, Z - 1]),
        )
        CHECKER.check('t.denominator == 1', t.denominator == 1)
    else:
        CHECKER.check(
            'all((p.denominator > 1 for p in bulk))',
            all(p.denominator > 1 for p in bulk),
        )
    if v2(t) == 0:
        CHECKER.check(
            'all((v2(p) > 0 for p in bulk[:-1])) and v2(Z) == 0',
            all(v2(p) > 0 for p in bulk[:-1]) and v2(Z) == 0,
        )
    return {
        'H': H,
        'k': k,
        'r': r,
        'h': str(h),
        'y': str(y),
        't': str(t),
        'X': str(x),
        'Y': str(Y),
        'Z': str(Z),
        'bulk_word': ''.join(letters),
        'bulk': [str(p) for p in bulk],
        'physical': [str(p) for p in physical],
        'q': q,
        's': s,
        'integral': h.denominator == 1,
        'terminal_is_W_source_residue': v2(t) == 0,
    }


def ceildiv(a: int, b: int) -> int:
    """Return the exact integer ceiling of a quotient."""
    return -(-a // b)


def deep_example(q: int) -> dict[str, object]:
    """Construct an ordinary deep return from its residue and interval."""
    s = 2
    while 3**s < 2 ** (q + s):
        s += 1
    H = q + s + 15
    b = 2**H
    lower_h = ceildiv(4 * b - 1, 3)
    A = 2 ** (q + s + 2)
    B = 2 ** (q + 2) + 5
    lower = max(ceildiv(9 * lower_h + B, A), ceildiv(lower_h + 1, 4 * 3 ** (s - 2)))
    upper = min((9 * (2 * b - 1) + B) // A, 2 * b // (4 * 3 ** (s - 2)))
    residue = (2 ** (q + 2) + 5) * pow(A, -1, 9) % 9
    if residue % 2 == 0:
        residue += 9
    t = lower + (residue - lower) % 18
    CHECKER.check('t <= upper', t <= upper)
    h = (A * t - B) // 9
    ans = expand(h, q + 1, s - 2, H)
    CHECKER.check(
        "ans['terminal_is_W_source_residue']", ans['terminal_is_W_source_residue']
    )
    return ans


def ordinary_returns(H: int) -> list[dict[str, object]]:
    """Enumerate every ordinary W first return at one finite height."""
    b = 2**H
    out = []
    for h in range(b, 2 * b):
        if h % 8 != 3 or not hole(Fraction(h), b):
            continue
        top, e = row(Fraction(h))
        landing, k = row(top)
        if e != 1 or k < 2 or landing >= 2 * b:
            continue
        y = landing
        r = 0
        while y < 2 * b and (not hole(y, b)):
            if y == 1:
                break
            y, e = row(y)
            if e != 1:
                break
            r += 1
        else:
            if hole(y, b):
                out.append(expand(h, k, r, H))
    return out


def main() -> int:
    """Check all stated recipes and retain no cached-success artifacts."""
    evidence_parser(__doc__, quick=False).parse_args()
    out = {}
    out['deep_H14'] = expand(27299, 5, 5, 14)
    out['deep_family'] = [deep_example(q) for q in range(2, 101)]
    Delta = 420491770248316829
    h0 = Fraction(155847245234497835317303, Delta)
    h1 = Fraction(169109472025724886276151, Delta)
    a = expand(h0, 12, 17, 18)
    b = expand(h1, 14, 20, 18)
    CHECKER.check(
        "Fraction(a['y']) == h1 and Fraction(b['y']) == h0",
        Fraction(a['y']) == h1 and Fraction(b['y']) == h0,
    )
    out['rational_cycle'] = [a, b]
    outer = expand(786403, 7, 8, 19)
    inner = expand(786427, 2, 0, 19)
    CHECKER.check(
        "Fraction(outer['X']) < Fraction(inner['X']) < Fraction(inner['Y']) < Fraction(outer['Y'])",
        Fraction(outer['X'])
        < Fraction(inner['X'])
        < Fraction(inner['Y'])
        < Fraction(outer['Y']),
    )
    CHECKER.check(
        "outer['terminal_is_W_source_residue'] and inner['terminal_is_W_source_residue']",
        outer['terminal_is_W_source_residue'] and inner['terminal_is_W_source_residue'],
    )
    out['nested_reset_witness'] = {'outer': outer, 'inner': inner}
    gap = [8, 12, 9, 8]
    CHECKER.check('gap[1] == 3 * gap[0] // 2', gap[1] == 3 * gap[0] // 2)
    CHECKER.check('gap[2] == 3 * gap[1] // 4', gap[2] == 3 * gap[1] // 4)
    CHECKER.check(
        'gap[3] == gap[2] + 1 - (gap[2] + 1 & -(gap[2] + 1))',
        gap[3] == gap[2] + 1 - (gap[2] + 1 & -(gap[2] + 1)),
    )
    CHECKER.check(
        "Fraction(outer['Y']) - Fraction(inner['Y']) == gap[0]",
        Fraction(outer['Y']) - Fraction(inner['Y']) == gap[0],
    )
    CHECKER.check(
        "Fraction(outer['bulk'][1]) - Fraction(inner['bulk'][1]) == gap[1]",
        Fraction(outer['bulk'][1]) - Fraction(inner['bulk'][1]) == gap[1],
    )
    CHECKER.check(
        "Fraction(outer['bulk'][2]) - Fraction(inner['bulk'][2]) == gap[2]",
        Fraction(outer['bulk'][2]) - Fraction(inner['bulk'][2]) == gap[2],
    )
    z = Fraction(inner['Z'])
    next_reset = z - 1 + 2 ** v2(z - 1)
    CHECKER.check(
        "Fraction(outer['bulk'][2]) - next_reset == gap[3]",
        Fraction(outer['bulk'][2]) - next_reset == gap[3],
    )
    out['gap_control'] = gap
    continuation = expand(884731, 2, 0, 19)
    CHECKER.check("continuation['y'] == '995323'", continuation['y'] == '995323')
    nxt, k1 = row(Fraction(995323))
    landing, k2 = row(nxt)
    CHECKER.check(
        '(k1, k2) == (1, 2) and landing == 1119739 and (landing >= 2 ** 20)',
        (k1, k2) == (1, 2) and landing == 1119739 and (landing >= 2**20),
    )
    out['nested_inner_continuation'] = {
        'next_return': continuation,
        'later_source': 995323,
        'later_landing': str(landing),
        'leaves_W': True,
    }
    z, Y, middle, znext = (405, 408, 612, 459)
    CHECKER.check('z - 1 & -(z - 1) == 4', z - 1 & -(z - 1) == 4)
    CHECKER.check(
        'Y == z - 1 + 4 and middle == 3 * Y // 2 and (znext == 3 * middle // 4)',
        z - 1 + 4 == Y and middle == 3 * Y // 2 and (znext == 3 * middle // 4),
    )
    CHECKER.check(
        '3 * 128 <= z < 6 * 128 and 3 * 128 <= Y < 6 * 128',
        3 * 128 <= z < 6 * 128 and 3 * 128 <= Y < 6 * 128,
    )
    CHECKER.check('z % 9 == znext % 9 == 0', z % 9 == znext % 9 == 0)
    CHECKER.check(
        '2 * z >= 6 * 128 + 3 and 2 * znext <= 9 * 128',
        2 * z >= 6 * 128 + 3 and 2 * znext <= 9 * 128,
    )
    CHECKER.check(
        'row(Fraction(179)) == (Fraction(269), 1)',
        row(Fraction(179)) == (Fraction(269), 1),
    )
    CHECKER.check(
        'row(Fraction(269)) == (Fraction(101), 3)',
        row(Fraction(269)) == (Fraction(101), 3),
    )
    out['guard_counterexample'] = {
        'H': 7,
        'nodes': [z, Y, middle, znext],
        'q': 2,
        'down_rows': 1,
    }
    out['census'] = {}
    inversion = None
    overlap = None
    for H in range(4, 16):
        ret = ordinary_returns(H)
        out['census'][H] = len(ret)
        rows = sorted(ret, key=lambda a: Fraction(a['X']))
        for i in range(len(rows)):
            left = rows[i]
            x, Y = (Fraction(left['X']), Fraction(left['Y']))
            for j in range(i + 1, len(rows)):
                right = rows[j]
                xx, YY = (Fraction(right['X']), Fraction(right['Y']))
                if xx >= Y:
                    break
                CHECKER.check('YY <= Y', YY <= Y)
                if overlap is None:
                    overlap = {'left': left, 'right': right}
                if YY < Y and inversion is None:
                    inversion = {'left': left, 'right': right}
        if inversion and H >= 12:
            break
    out['first_nested_arcs'] = overlap
    out['first_reset_inversion'] = inversion
    CHECKER.check(
        'complete ordinary path census',
        out['census']
        == dict(zip(range(4, 16), (1, 0, 1, 3, 6, 9, 20, 38, 77, 154, 309, 617))),
    )
    for multiplier, offset, orbit in (
        (3, -1, (5, 7)),
        (3, -1, (17, 25, 37, 55, 41, 61, 91)),
        (5, 1, (13, 33, 83)),
        (5, 1, (17, 43, 27)),
    ):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = multiplier * x + offset
            CHECKER.check(
                'literal ordinary comparison-map cycle',
                numerator // (numerator & -numerator) == y,
            )
    print(
        'Integral rotation/carry expansion, literal paths, exact failed repairs and controls checked'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
