"""Exact evidence for the reset-quotient energy comparison.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
reset_quotient_energy/evidence/main.py

Default and --quick have identical coverage, normally taking a few seconds.
Exact integers and fractions, stdlib and tools only; no output files written.
Checks 64 odd starts below 128 through five resets, six cylinder lifts,
six compact terminating pd witnesses, ten deep-entry controls, and the
specified content, omitted-reset and signed-normalization controls.
The owner proves the asymptotic statements. Finite replay proves no H1 law
and does not verify any external potential-theory theorem.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from pathlib import Path

from tools import Checker, evidence_parser


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def val(x, p):
    need(x != 0, 'nonzero valuation argument')
    x, k = abs(x), 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def reset_rows(n, count, sign=1):
    start, t, O, C, rows = n, 0, 0, 0, []
    for _ in range(count):
        need(n > 0 and n % 2 and n + sign > 0, 'ordinary positive odd start')
        d = val(n + sign, 2)
        m = (n + sign) >> d
        after = 3**d * m - sign
        e = val(after, 2)
        nxt = after >> e
        if nxt + sign == 0:
            break
        D = val(nxt + sign, 2)
        mp = (nxt + sign) >> D
        k = 2**e - 1
        g = gcd(3**d * m, k)
        a, b = 3**d * m // g, k // g
        need(
            gcd(a, b) == 1 and a > b and a % 2 and b % 2,
            'primitive positive odd quotient',
        )
        need(2 ** (D + e) * mp == 3**d * m + sign * k, 'reset with carrier')
        need(mp % g == 0, 'content divides the integer next core')
        need(a > (2**D - sign) * b, 'oriented real contact bound')
        need(val(a + sign * b, 2) == D + e, 'exact binary contact')
        need(
            val(a, 3) == max(d + val(m, 3) - val(k, 3), 0),
            'exact ternary contact after primitive reduction',
        )
        scale = Fraction(3 ** (O + d), 2 ** (t + d))
        zeta = Fraction(C + 2**t, 3**O)
        need(
            Fraction(k * a, b) / scale == start + sign * zeta,
            'seed-eliminating normalization',
        )
        row = dict(
            n=n,
            t=t,
            O=O,
            C=C,
            d=d,
            e=e,
            D=D,
            B=D + e,
            m=m,
            mp=mp,
            k=k,
            g=g,
            a=a,
            b=b,
            u=Fraction(b, a),
            scale=scale,
            zeta=zeta,
        )
        for j in range(d + e):
            need(n % 2 == int(j < d), 'literal branch')
            n = (3 * n + sign) // 2 if n % 2 else n // 2
        need(n == nxt, 'actual endpoint')
        C = 3**d * C + 2**t * (3**d - 2**d)
        O += d
        t += d + e
        need(2**t * n == 3**O * start + sign * C, 'full prefix identity')
        rows.append(row)
    return rows


def energy(rows, edges):
    R = len(rows)
    h = [0] * R
    gamma, vtwo, vthree = 1, 0, 0
    for i, j, w in edges:
        need(w > 0, 'positive integer energy weight')
        r, s = rows[i], rows[j]
        delta = abs(r['b'] * s['a'] - s['b'] * r['a'])
        need(delta > 0, 'distinct points')
        need(val(delta, 2) >= min(r['B'], s['B']), 'binary pair contact')
        if r['B'] != s['B']:
            need(val(delta, 2) == min(r['B'], s['B']), 'unequal binary contacts')
        need(
            val(delta, 3) >= min(val(r['a'], 3), val(s['a'], 3)), 'ternary pair contact'
        )
        need(
            delta * (2 ** min(r['D'], s['D']) - 1) < r['a'] * s['a'],
            'strict real pair contact',
        )
        gamma *= delta**w
        vtwo += w * val(delta, 2)
        vthree += w * val(delta, 3)
        h[i] += w
        h[j] += w
    H = sum(h)
    weights = sum(w for _, _, w in edges)
    need(H == 2 * weights, 'height incidence')
    height = prod(r['a'] ** q for r, q in zip(rows, h))
    core = prod(r['m'] ** q for r, q in zip(rows, h))
    ratios = [Fraction(3 ** r['d'], 2 ** r['B']) * (1 + r['u']) for r in rows]
    need(
        all(ratio == Fraction(r['mp'], r['m']) for ratio, r in zip(ratios, rows)),
        'every reset in cocycle',
    )
    initial = Fraction(rows[0]['m'] ** H)
    terminal = Fraction(rows[-1]['mp'] ** H)
    for j, ratio in enumerate(ratios):
        initial *= ratio ** sum(h[j + 1 :])
        terminal /= ratio ** sum(h[: j + 1])
    need(initial == core == terminal, 'both weighted endpoint identities')
    need(
        height
        == core * prod(Fraction(3 ** r['d'], r['g']) ** q for r, q in zip(rows, h)),
        'primitive height split',
    )
    residual = gamma // (2**vtwo * 3**vthree)
    need(
        gamma == residual * 2**vtwo * 3**vthree and gcd(residual, 6) == 1,
        'uncontrolled-prime integer',
    )
    arch = Fraction(gamma, height)
    need(
        arch * Fraction(1, 2**vtwo * 3**vthree * residual) == Fraction(1, height),
        'global product formula',
    )
    return dict(
        height_bits=height.bit_length(),
        residual_bits=residual.bit_length(),
        residual=residual,
        gamma=gamma,
        v2=vtwo,
        v3=vthree,
        h=h,
        m0_bits=rows[0]['m'].bit_length(),
        terminal_bits=rows[-1]['mp'].bit_length(),
    )


def word_data(depths):
    word = []
    for i, d in enumerate(depths):
        word.extend([1] * d)
        if i + 1 < len(depths):
            word.append(0)
    O = C = 0
    for t, b in enumerate(word):
        if b:
            O += 1
            C = 3 * C + 2**t
    return word, O, C


def log2_mod3(c, power):
    e = 0 if c % 3 == 1 else 1
    mod, period = 3, 2
    for _ in range(1, power):
        mod *= 3
        hits = [
            e + j * period for j in range(3) if pow(2, e + j * period, mod) == c % mod
        ]
        need(len(hits) == 1, 'unique ternary exponent lift')
        e = hits[0]
        period *= 3
    return e, period


def terminal(depths, repeat):
    word, O, C = word_data(depths)
    L = len(word)
    residue, P = log2_mod3(C, O + 1)
    lower = max(L + 1, C.bit_length() + 1)
    H = residue + max(0, (lower - residue + P - 1) // P) * P + repeat * P
    numerator = 2**H - C
    need(
        numerator > 0 and numerator % 3 ** (O + 1) == 0,
        'positive terminal seed, ternary class',
    )
    n = numerator // 3**O
    x = n
    for bit in word:
        need(x % 2 == bit, 'full terminal prefix')
        x = (3 * x + 1) // 2 if bit else x // 2
    need(x == 2 ** (H - L), 'certified all-even terminal tail')
    run_depth = []
    for i, d in enumerate(depths):
        run_depth.extend(range(d, 0, -1))
        if i + 1 < len(depths):
            run_depth.append(0)
    t = 0
    for d in depths:
        need(
            all(3 * run_depth[j] - 2 * (j - t) <= 3 * d for j in range(t, L)),
            'pd on full specified prefix',
        )
        need(3 - 2 * (L - t) <= 3 * d, 'pd on entire terminal and trivial-cycle tail')
        t += d + 1
    rows = reset_rows(n, len(depths) - 1)
    need(
        [r['d'] for r in rows] == depths[:-1] and [r['D'] for r in rows] == depths[1:],
        'intended pd depths',
    )
    need(
        all(
            r['e'] == 1 and r['g'] == 1 and r['b'] == 1 and val(r['a'], 3) == r['d']
            for r in rows
        ),
        'one-gap primitive controls',
    )
    for i, j in combinations(range(len(rows)), 2):
        delta = rows[j]['a'] - rows[i]['a']
        need(
            val(delta, 2) == depths[i + 1] + 1 and val(delta, 3) == depths[i],
            'exact fixed contacts at both primes',
        )
    out = energy(rows, [(i, j, 1) for i, j in combinations(range(len(rows)), 2)])
    return dict(
        depths=depths,
        repeat=repeat,
        H=H,
        period=P,
        seed_bits=n.bit_length(),
        **{k: v for k, v in out.items() if k not in ('gamma', 'residual')},
    )


def cylinder(config):
    depths = config['depths']
    word, O, C = word_data(depths)
    L = len(word) + 1
    n0 = (-C * pow(3**O, -1, 2**L)) % 2**L
    n0 += 2**L * ((-n0 * pow(2**L, -1, 3)) % 3)
    base = reset_rows(n0, 3)
    pairs = list(combinations(range(3), 2))
    E = 1 + max(val(base[j]['a'] - base[i]['a'], 3) for i, j in pairs)
    M = 2**L * 3**E
    second = reset_rows(n0 + M, 3)
    slopes = [s['a'] - r['a'] for r, s in zip(base, second)]
    summary = []
    need(
        n0 == config['initial_seed'] and M == config['modulus'],
        'retained cylinder parameters',
    )
    need(slopes == config['denominator_slopes'], 'retained affine slopes')
    for parameter in config['parameters']:
        rows = reset_rows(n0 + M * parameter, 3)
        need(
            all(
                r['a'] == b['a'] + s * parameter for r, b, s in zip(rows, base, slopes)
            ),
            'primitive denominator affine in one seed parameter',
        )
        for i, j in pairs:
            need(slopes[j] != slopes[i], 'nonzero pair slope')
            need(
                rows[j]['a'] - rows[i]['a']
                == base[j]['a'] - base[i]['a'] + parameter * (slopes[j] - slopes[i]),
                'exact linear minor',
            )
        out = energy(rows, [(i, j, 1) for i, j in pairs])
        summary.append(
            dict(
                parameter=parameter,
                seed=n0 + M * parameter,
                **{k: v for k, v in out.items() if k not in ('gamma', 'residual')},
            )
        )
    return dict(n0=n0, modulus=M, slopes=slopes, summary=summary)


def signed_normalization():
    """Realize the same finite run word under both actual signed maps."""
    depths = [2, 3, 4, 5]
    word, O, C = word_data(depths)
    L = len(word) + 1
    rows_by_sign = {}
    for sign in (1, -1):
        seed = (-sign * C * pow(3**O, -1, 2**L)) % 2**L + 3 * 2**L
        rows = reset_rows(seed, 3, sign)
        need([r['d'] for r in rows] == depths[:-1], 'signed actual run depths')
        need([r['D'] for r in rows] == depths[1:], 'signed next run depths')
        need(all(r['e'] == 1 for r in rows), 'signed even gaps')
        rows_by_sign[sign] = (seed, rows)
    for i, j in combinations(range(3), 2):
        distances = []
        for sign, (seed, rows) in rows_by_sign.items():
            normalized = [Fraction(r['k'], 1) / (r['scale'] * r['u']) for r in rows]
            need(
                all(z == seed + sign * r['zeta'] for z, r in zip(normalized, rows)),
                'normalized actual coordinates',
            )
            difference = normalized[j] - normalized[i]
            need(
                difference == sign * (rows[j]['zeta'] - rows[i]['zeta']),
                'normalized difference loses seed',
            )
            need(difference != 0, 'nonzero normalized pair difference')
            distances.append(abs(difference))
        need(distances[0] == distances[1], 'absolute difference loses sign')


def main():
    evidence_parser('Check the exact reset-energy height account').parse_args()
    checks = Checker()
    assets = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )

    general, row_count = 0, 0
    for n in range(1, 128, 2):
        rows = reset_rows(n, 5)
        row_count += len(rows)
        distinct = []
        for i, r in enumerate(rows):
            if all(r['u'] != rows[j]['u'] for j in distinct):
                distinct.append(i)
        if len(distinct) < 2:
            continue
        energy(rows, [(i, j, 1 + (i + j) % 3) for i, j in combinations(distinct, 2)])
        general += 1
    checks.check(
        '320 literal resets and 63 weighted distinct-point comparisons',
        row_count == 320 and general == 63,
    )

    r = reset_rows(13, 1)[0]
    checks.check(
        'primitive content includes the ternary factor at 13 -> 5',
        (r['d'], r['m'], r['e'], r['g'], r['a'], r['b']) == (1, 7, 2, 3, 7, 1)
        and gcd(r['m'], r['k']) == 1,
    )
    rows = reset_rows(27, 2)
    ratios = [Fraction(r['mp'], r['m']) for r in rows]
    checks.check(
        'omitting the intermediate reset changes the core endpoint',
        ratios == [Fraction(1, 7), Fraction(61)]
        and Fraction(rows[-1]['mp'], rows[0]['m']) == Fraction(61, 7)
        and ratios[0] != Fraction(rows[-1]['mp'], rows[0]['m']),
    )

    config = assets['cylinder']
    need(config['parameters'] == [0, 1, 2, 5, 19, 1000], 'complete cylinder domain')
    result = cylinder(config)
    checks.check(
        'six same-word lifts retain exact affine minors and local contacts',
        len(result['summary']) == 6
        and all(
            r['v2'] == config['v2'] and r['v3'] == config['v3']
            for r in result['summary']
        ),
    )
    checks.check(
        'cylinder residual products are recomputed at every retained input',
        [r['residual_bits'] for r in result['summary']] == config['residual_bits'],
    )

    expected_domain = [
        ([1, 2, 3], 0),
        ([1, 2, 3], 1),
        ([2, 3, 4], 0),
        ([2, 3, 4], 1),
        ([1, 2, 3, 4], 0),
        ([1, 2, 3, 4], 1),
    ]
    controls = assets['terminal_controls']
    need(
        [(r['depths'], r['repeat']) for r in controls] == expected_domain,
        'complete terminal-control domain',
    )
    for index, control in enumerate(controls):
        result = terminal(control['depths'], control['repeat'])
        need(
            result['H'] == control['exponent']
            and result['period'] == control['period'],
            'terminal exponent reconstructed from ternary lifting',
        )
        need(
            result['seed_bits'] == control['seed_bits']
            and result['residual_bits'] == control['residual_bits'],
            'retained sizes recomputed from exact seed and pair minors',
        )
        if control['depths'] == [1, 2, 3, 4]:
            need((result['v2'], result['v3']) == (10, 4), 'three-point contact sums')
        checks.check(
            f'terminal control {index + 1}: full pd tail and residual product', True
        )

    for r in range(1, 11):
        D = 6 * r + 1
        m = (2 ** (D + 1) - 1) // 3
        n = 2 * m - 1
        row = reset_rows(n, 1)[0]
        need(
            (row['d'], row['e'], row['D'], row['mp']) == (1, 1, D, 1),
            'actual deep-entry construction',
        )
        need(
            (row['a'], row['b']) == (2 ** (D + 1) - 1, 1) and val(row['a'], 3) == 1,
            'fixed ternary contact at deep entry',
        )
    checks.check('ten deep actual entries have ternary contact one', True)
    signed_normalization()
    checks.check(
        'three actual signed pairs lose seed and sign after normalization', True
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
