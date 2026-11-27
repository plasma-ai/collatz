"""Verify complete finite-prefix quotient polygons and root-aware selection.

Saved rational witnesses are checked against the full original constraints.
All finite minima are certified by exhaustive transverse intervals, without
calling their optimizer. This is author evidence, not an independent review.
"""

import math
import sys
from pathlib import Path

import flint

from tools import evidence_parser

sys.set_int_max_str_digits(100000)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from certificates import (  # noqa: E402
    CASES,
    CHECK,
    Q,
    asset,
    det,
    dot,
    in_rowspan,
    polygons,
    require,
    residue,
    roots,
    selection,
)


def orbit(seed, count, a=3, eta=1):
    out = []
    x = seed
    for _ in range(count):
        bit = x % 2
        out.append(bit)
        x = (a * x + eta) // 2 if bit else x // 2
    return out


def word(kind, length):
    if kind == 'real26':
        return orbit(63728127, length)
    out = []
    i, depth, total_d, total_g, power = 0, 4, 0, 0, 1
    while len(out) < length:
        if kind == 'tm':
            out.extend([1] * depth + [0])
            depth += 1 + (i.bit_count() & 1)
        elif kind == 'burst':
            d = 16 + i
            b = (3 * (d + 1) - math.isqrt(d - 1) - 3) // 4
            out.extend([1] * d + [0] + [1, 0] * b)
        elif kind == 'balanced':
            d = 4 + ((i + 1).bit_length() - 1) // 4
            power *= 3**d
            total_d += d
            next_g = power.bit_length() - 1 - total_d - ((i + 2).bit_length() - 1) // 2
            out.extend([1] * d + [0] * (next_g - total_g))
            total_g = next_g
        else:
            raise ValueError(kind)
        i += 1
    return out[:length]


def norm(poly, z):
    return max(dot(f['lam'], z) / Q(*f['b']) for f in poly['facets'])


def finite_inputs():
    expected = {('burst', n) for n in range(44, 49)}
    expected.update(('tm', n) for n in (40, 60, 80))
    expected.update(('balanced', n) for n in (40, 44, 48))
    expected.add(('real26', 68))
    require(
        'exact declared twelve-case coverage',
        len(CASES) == 12 and {(c['family'], c['n']) for c in CASES} == expected,
    )
    for c in CASES:
        letters = list(map(int, c['prefix']))
        B = len(letters)
        require(
            'explicit prefix agrees with its specified family and natural horizon',
            letters == word(c['family'], B)
            and letters[-1] == 1
            and sum(letters) == c['N'] + 1
            and c['N'] == (19 * c['n'] + 5) // 10,
        )
        require(
            'complete-prefix residue', residue(letters, B, c['a'], c['eta']) == c['rho']
        )
    print(
        'Twelve explicit parity prefixes, their families and exact data horizons passed'
    )


def comparisons(all_polys, all_selections, all_roots):
    by_key = {(p['kind'], p['n']): p for p in all_polys}
    totals = (
        len(all_polys),
        sum(len(p['support_queries']) for p in all_polys),
        sum(len(s['rows']) for s in all_selections),
        sum(
            len(r['formal_extensions']) + len(r.get('nonzero_extensions', []))
            for r in all_roots
        ),
    )
    require(
        'declared polygons, supports, exact-bit cosets and frontier cosets',
        totals == (12, 2920, 1586, 26),
    )
    for c in CASES:
        key = (c['family'], c['n'])
        p = by_key[key]
        s = next(x for x in all_selections if (x['kind'], x['n']) == key)
        r = next(x for x in all_roots if (x['kind'], x['n']) == key)
        require(
            'input bundle and complete certificates describe the same case',
            p['N'] == r['N'] == c['N']
            and s['bits'] == r['bits'] == len(c['prefix'])
            and s['rho'] == c['rho']
            and s['best'] == c['exact_bit_optimum']
            and r['primitive_minimum'] == c['frontier_minimum']
            and all(r[k] == v for k, v in c['integer_lifts'].items()),
        )
        vertices = [tuple(Q(*v) for v in z) for z in p['vertices']]
        b = max(abs(63728128 * x + y) for x, y in vertices)
        require(
            'exact area, root norm and evaluation width comparison',
            2 * b <= Q(*p['area']) * norm(p, (1, -63728128)) <= 4 * b,
        )
        if c['family'] == 'tm':
            floor_log = {40: 23, 60: 34, 80: 44}[c['n']]
            require(
                'binary-digit ramp global gain and positive maximizing image',
                2**floor_log < Q(*s['best']['gain']) < 2 ** (floor_log + 1)
                and all(z > 0 for z in s['best']['z'])
                and r['primitive_minimum']['admissible_positive_root'] is None,
            )
        if c['family'] == 'real26':
            B = len(c['prefix'])
            root = r['primitive_minimum']
            nz = r['nonzero_frontier']
            require(
                'actual seed excludes the precise vanishing frontier direction',
                root['z'] == [1, -63728128]
                and root['actual_zero']
                and root['admissible_positive_root'] == 63728127
                and 2**159 < Q(2**B) / Q(*root['h']) < 2**160
                and 2**24 < Q(2**B) / Q(*nz['h']) < Q(*s['best']['gain'])
                and 2**24 < Q(*s['best']['gain']) < 2**25,
            )
    for n, low, high in [(44, 4, 5), (45, 0, 0), (46, 0, 1), (47, 1, 2)]:
        old, new = by_key['burst', n], by_key['burst', n + 1]
        dilation = max(norm(new, tuple(Q(*x) for x in v)) for v in old['vertices'])
        require(
            f'burst {n} to {n + 1}: complete global norm dilation',
            dilation == 1 if low == high else 2**low < dilation < 2**high,
        )
    require(
        'twenty-five complete integer lifts retained',
        sum(len(c['integer_lifts']) for c in CASES) == 25,
    )
    print(
        'Global comparisons, root capture, root exclusion and all integer lifts passed'
    )


def root_deflation():
    for a, eta, seed in [(3, 1, 63728127), (3, 1, 7), (3, -1, 5), (5, 1, 1)]:
        x = seed
        Y = (a - 2) * seed + eta
        even = previous_even = 0
        previous = None
        coefficients, values = [], []
        while len(values) < 200:
            if x % 2 == 0:
                even += 1
                x //= 2
                continue
            c = eta * (2**even - 2**previous_even)
            numerator = (Y if previous is None else a * previous) + c
            require(
                'integer deflated carry and exact original-state identity',
                numerator % 2 == 0
                and numerator > 0
                and numerator == 2**even * ((a - 2) * x + eta),
            )
            previous = numerator // 2
            values.append(previous)
            coefficients.append(c)
            previous_even = even
            x = (a * x + eta) // 2
        if seed == 63728127:
            case = next(c for c in CASES if c['family'] == 'real26')
            P = flint.fmpz_poly(case['integer_lifts']['minimum_lift']['P'])
            n, N = case['n'], case['N']
            B = flint.fmpz_poly(
                [
                    sum(int(P[i]) * coefficients[j - i] for i in range(j + 1))
                    for j in range(n + 1)
                ]
            )
            D, rem = divmod(B + Y * P, flint.fmpz_poly([2, -3]))
            require(
                'actual root integer factor and asymmetric approximation',
                not rem
                and D.degree() <= n - 1
                and all(
                    sum(int(P[i]) * values[j - i] for i in range(min(j, n) + 1))
                    == int(D[j])
                    for j in range(N)
                ),
            )
        else:
            n, N = 40, 76
            weights = [2**i * a ** (n - i) for i in range(n + 1)]
            A = [
                [Q(coefficients[j - i], weights[i]) for i in range(n + 1)]
                for j in range(n + 1, N)
            ]
            b = [
                sum(
                    Q(weights[j] * coefficients[j - i], weights[i])
                    for j in range(i, n + 1)
                )
                for i in range(n + 1)
            ]
            require(
                'cycle image is exactly its actual root line',
                in_rowspan([Y + v for v in b], A)
                and not in_rowspan([Q(1)] * (n + 1), A),
            )
            original = (a - 2, eta - Y)
            require(
                'control original-coordinate content and root',
                original[0] * seed + original[1] == 0
                and math.gcd(*original) == (3 if a == 5 else 1),
            )
    require(
        'seed-seven original affine root is unchanged',
        all(Q(9 * (s - 7), 4096) == Q(9, 512) * (Q(s + 1, 8) - 1) for s in (1, 7, 15)),
    )
    print(
        'Eight hundred integer deflation coefficients, polynomial factor and cycle controls passed'
    )


def main():
    evidence_parser(
        'Check complete prefix selection and root-aware quotient certificates.',
        quick=False,
    ).parse_args()
    finite_inputs()
    all_polys, all_selections, all_roots = [], [], []
    for family in ('burst', 'tm', 'balanced', 'real'):
        ppath = HERE / 'assets' / f'{family}_polygon.json.gz'
        spath = HERE / 'assets' / f'{family}_selection.json.gz'
        rpath = HERE / 'assets' / f'{family}_root.json.gz'
        data = polygons(ppath)
        selection(spath, data)
        roots(rpath, data)
        all_polys.extend(data)
        all_selections.extend(asset(spath))
        all_roots.extend(asset(rpath))
    comparisons(all_polys, all_selections, all_roots)
    root_deflation()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
