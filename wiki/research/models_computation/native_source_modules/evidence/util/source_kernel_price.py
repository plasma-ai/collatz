"""Full fixed-source price test of the 119-sign minimum-order kernel.

Reconstruct the retained 193-sign positive source, its 119-sign rank-two
contact kernel, full affine refunds, a complete fixed-image coset minimum,
an exact real dual and seven primitive dyadic endpoint repairs. Every
mathematical predicate is exact and remains active under optimized Python.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

from flint import fmpz_mat

from .checks import require

BASE = Path(__file__).resolve().parents[6]
ASSET = (
    BASE
    / 'wiki/theory/models_computation/L11248_primitive_bm_height_bound/evidence/assets/counterexample.json'
)
P, Q, R = 243, 128, 115


def ck(ok: bool, label: str) -> None:
    """Keep every obligation active under optimized Python."""
    require(label, ok)


def dot(x: list[int | F], y: list[int | F]) -> F:
    """Evaluate a complete dimension-checked rational scalar product."""
    ck(len(x) == len(y), 'complete dot product')
    return sum((a * b for a, b in zip(x, y)), F(0))


def v2(n: int) -> int:
    """Return the exact binary valuation of a nonzero integer."""
    ck(n != 0, 'nonzero valuation argument')
    return (abs(n) & -abs(n)).bit_length() - 1


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Return a positive gcd and its signed Bezout coefficients."""
    aa, bb = abs(a), abs(b)
    x0, x1, y0, y1 = 1, 0, 0, 1
    while bb:
        q, rem = divmod(aa, bb)
        aa, bb = bb, rem
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return aa, x0 if a >= 0 else -x0, y0 if b >= 0 else -y0


def bits(r: int | F) -> int | None:
    """Certify the binary exponent of an exact nonzero absolute value."""
    r = abs(F(r))
    if not r:
        return None
    k = r.numerator.bit_length() - r.denominator.bit_length()
    if (F(2) ** k) > r:
        k -= 1
    ck(F(2) ** k <= r < F(2) ** (k + 1), 'exact binary size interval')
    return k


def data() -> dict:
    """Reconstruct the full source and saturated minimal-order kernel."""
    w = json.loads(ASSET.read_text())
    h = w['signs']
    d, k = 60, 59
    rows = [r['w'] for r in w['repair']]
    ck(
        fmpz_mat([[h[s + i] for i in range(61)] for s in range(59)]).rank() == 59,
        'complete contact rank',
    )
    ck(
        fmpz_mat([[h[s + i] for i in range(60)] for s in range(60)]).rank() == 60,
        'minimal recurrence order is sixty',
    )
    for row in rows:
        ck(len(row) == 61 and row[-1] and gcd(*row) == 1, 'primitive actual-degree row')
        ck(
            all(sum(row[i] * h[s + i] for i in range(61)) == 0 for s in range(k)),
            'all 59 complete sign equations',
        )
    plucker = gcd(
        *(
            rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]
            for i, j in combinations(range(61), 2)
        )
    )
    ck(plucker == 1, 'repair pair spans the full saturated integer kernel')
    ck(len(h) == 119 and len(rows) == 2, 'entire declared source and kernel domain')
    source = int(w['native_source_t0'])
    n = 36 * source - 5
    fixtures = json.loads(ASSET.with_name('native_words.json').read_text())
    full = [r for r in fixtures if r['K'] == 64 and r['family'] == 'binary_toy']
    ck(
        len(full) == 1 and len(full[0]['h']) == 193 and full[0]['h'][:119] == h,
        'unchanged full 193-sign native source',
    )
    b = [230 * source - 17]
    A = [F(115, 18)]
    B = [F(269, 18)]
    for sign in full[0]['h']:
        z = P * b[-1] + R * sign
        ck(z % Q == 0, 'every native integer endpoint')
        b.append(z // Q)
        A.append(P * A[-1] / Q)
        B.append((P * B[-1] + R * sign) / Q)
    ck(
        all(a * n + c == v for a, c, v in zip(A, B, b)),
        'all affine coordinates retain original n',
    )
    ck(all(x > 1 and x % 230 == 213 for x in b), 'all positive native chart guards')
    ck(all(x > 0 for x in A + B), 'positive original affine coordinates')
    return {
        'h': h,
        'D': d,
        'K': k,
        'n': n,
        't0': source,
        'b': b,
        'A': A,
        'B': B,
        'rows': rows,
        'plucker': plucker,
    }


def price(dat: dict, row: list[int | F]) -> dict:
    """Pay the whole original form and distinguish its two precisions."""
    D, K, n = dat['D'], dat['K'], dat['n']
    row = list(map(F, row))
    ck(len(row) == D + 1, 'complete declared row')
    ck(
        all(dot(row, dat['h'][s : s + D + 1]) == 0 for s in range(K)),
        'complete contact after reduction',
    )
    a = dot(row, dat['A'][: D + 1]) / 2
    b = dot(row, dat['B'][: D + 1]) / 2
    E = dot(row, dat['b'][: D + 1]) / 2
    ck(a * n + b == E, 'entire original endpoint functional')
    den = lcm(a.denominator, b.denominator)
    ai, bi = int(a * den), int(b * den)
    content = gcd(ai, bi)
    ck(content > 0, 'nonzero affine image')
    ai //= content
    bi //= content
    value = ai * n + bi
    bill = F(den, content) * sum(abs(v) * x for v, x in zip(row, dat['b'][: D + 1])) / 2
    coeffbill = abs(ai) * n + abs(bi)
    # This displayed coefficient ceiling separately pays both original coordinates.
    splitbill = (
        F(den, content)
        * sum(
            abs(v) * (abs(aa) * n + abs(bb))
            for v, aa, bb in zip(row, dat['A'], dat['B'])
        )
        / 2
    )
    ck(
        splitbill >= bill >= abs(value),
        'complete signed endpoint and original coefficient bills',
    )
    rd = lcm(*(v.denominator for v in row))
    ri = [int(v * rd) for v in row]
    ck(
        (rd * E).denominator == 1 and int(rd * E) % Q**K == 0,
        'complete integer-row conductor',
    )
    row_content = gcd(*ri)
    row_scale = F(rd, row_content)
    primitive_row = [int(x * row_scale) for x in row]
    ck(
        gcd(*primitive_row) == 1,
        'primitive full coefficient row before formal precision',
    )
    primitive_value = dot(primitive_row, dat['b'][: D + 1]) / 2
    ck(
        primitive_value.denominator == 1 and primitive_value.numerator % Q**K == 0,
        'primitive coefficient row retains the entire native conductor',
    )
    raw_a, raw_b = row_scale * a, row_scale * b
    dd = lcm(raw_a.denominator, raw_b.denominator)
    gg = gcd(int(raw_a * dd), int(raw_b * dd))
    formal = 7 * K + v2(dd) - v2(gg)
    ck(formal <= 7 * (D + K) + 2, 'complete contact-only precision ceiling')
    common = 36 * Q**D
    common_image = [common * raw_a, common * raw_b]
    ck(
        all(x.denominator == 1 for x in common_image),
        'complete common-denominator affine image',
    )
    image_content = gcd(*(int(x) for x in common_image))
    odd_content = image_content >> v2(image_content)
    primitive_bill = F(
        sum(abs(x) * wt for x, wt in zip(primitive_row, dat['b'][: D + 1])), 2
    )
    ck(
        bill / F(2) ** formal == primitive_bill * 9 / (Q**K * odd_content),
        'all scalar refunds in the native-paid bill',
    )
    out = {
        'row_denominator': str(rd),
        'row_content': str(row_content),
        'raw_E': str(E),
        'original_pair': [str(ai), str(bi)],
        'affine_denominator': str(den),
        'affine_content': str(content),
        'value': str(value),
        'formal_precision': formal,
        'odd_image_content': str(odd_content),
        'native_paid_bits': bits(bill / F(2) ** formal),
        'endpoint_bill': str(bill),
        'split_bill': str(splitbill),
        'pair_bill': str(coeffbill),
        'coefficient_norm': str(sum(map(abs, row))),
    }
    if value:
        vv = v2(value)
        odd = abs(value) >> vv
        ck(vv >= formal, 'entire formal precision survives the exact content refund')
        out.update(
            K=vv,
            odd_endpoint=str(odd),
            odd_bits=odd.bit_length(),
            paid_bits=bits(splitbill / F(2) ** vv),
            endpoint_paid_bits=bits(bill / F(2) ** vv),
            pair_paid_bits=bits(F(coeffbill) / F(2) ** vv),
            row_bits=bits(sum(map(abs, row))),
        )
    return out


def run() -> dict:
    """Reconstruct all finite prices, exact extrema and native controls."""
    dat = data()
    u, v = dat['rows']
    weights = [F(x, 2) for x in dat['b'][:61]]
    evals = [dot(w, weights) for w in (u, v)]
    ck(all(x.denominator == 1 for x in evals), 'integer endpoint images')
    e0, e1 = map(int, evals)
    for row, ev in zip((u, v), (e0, e1)):
        for j in range(60):
            endpoint = dot(row, dat['b'][j : j + 61]) / 2
            ck(
                endpoint.denominator == 1 and Q**j * endpoint == P**j * ev,
                'entire contact endpoint recurrence and nonunit tail',
            )
    g, x, y = egcd(e0, e1)
    ck(g == x * e0 + y * e1 and g % Q**59 == 0, 'full least positive source image')
    base = [x * a + y * b for a, b in zip(u, v)]
    zero = [(e1 // g) * a - (e0 // g) * b for a, b in zip(u, v)]
    ck(
        dot(zero, weights) == 0 and dot(base, weights) == g,
        'source quotient and zero module',
    )
    candidates = {0}
    for a, b in zip(base, zero):
        if b:
            z = F(-a, b)
            q = z.numerator // z.denominator
            candidates.update((q, q + 1))

    def cost(k: int) -> F:
        return sum(abs(a + k * b) * wt for a, b, wt in zip(base, zero, weights))

    kbest = min(candidates, key=cost)
    best = [a + kbest * b for a, b in zip(base, zero)]
    # Convexity plus the neighboring values certifies the entire integer coset.
    ck(
        cost(kbest) <= cost(kbest - 1) and cost(kbest) <= cost(kbest + 1),
        'global integer minimum of the complete fixed-value coset',
    )
    reports = {
        name: price(dat, row)
        for name, row in [
            ('repair0', u),
            ('repair1', v),
            ('zero', zero),
            ('least_image', best),
        ]
    }
    # The complete real quotient minimum occurs on a coefficient-zero ray.
    rays = [(1, 0), (0, 1)] + [(v[i], -u[i]) for i in range(61) if u[i] or v[i]]
    rr = []
    for a, b in rays:
        row = [a * c + b * d for c, d in zip(u, v)]
        value = a * e0 + b * e1
        if not value:
            continue
        norm = sum(abs(x) * wt for x, wt in zip(row, weights))
        rr.append((norm / abs(value), a, b))
    real = min(rr, key=lambda r: r[0])
    norm, a, b = real
    rrow = [a * c + b * d for c, d in zip(u, v)]
    reports['real_minimizer'] = price(dat, rrow)
    for scalar in (F(2**40), F(17, 13), F(1, 2**20)):
        scaled = price(dat, [scalar * x for x in u])
        ck(
            all(
                scaled[key] == reports['repair0'][key]
                for key in (
                    'original_pair',
                    'formal_precision',
                    'K',
                    'endpoint_bill',
                    'split_bill',
                )
            ),
            'rational scalar and row-content refunds preserve full price and precision',
        )
    # Complete dual for the real minimum, using its coefficient-zero ray.
    value = a * e0 + b * e1
    if value < 0:
        rrow = [-x for x in rrow]
        value = -value
    sigma = [F((x > 0) - (x < 0)) for x in rrow]
    zeros = [i for i, x in enumerate(rrow) if not x]
    ck(len(zeros) == 1, 'one exact coefficient-zero face for the full real minimum')
    j = zeros[0]
    sigma[j] = (norm * e0 - sum(s * w * x for s, w, x in zip(sigma, weights, u))) / (
        weights[j] * u[j]
    )
    ck(abs(sigma[j]) <= 1, 'complete real dual lies in its coefficient box')
    ck(
        all(
            sum(s * w * x for s, w, x in zip(sigma, weights, row)) == norm * ev
            for row, ev in [(u, e0), (v, e1)]
        ),
        'real dual for both independent kernel directions',
    )
    au, bu = dot(u, dat['A'][:61]) / 2, dot(u, dat['B'][:61]) / 2
    av, bv = dot(v, dat['A'][:61]) / 2, dot(v, dat['B'][:61]) / 2
    ck(
        F('1.14844147569920') < norm < F('1.14844147569922'),
        'rational bracket for the complete real minimum',
    )
    determinant = au * bv - av * bu
    ck(determinant != 0, 'entire original affine image has rank two')
    common = 36 * Q**60
    rational_C = [[common * z for z in row] for row in ((au, av), (bu, bv))]
    ck(
        all(x.denominator == 1 for row in rational_C for x in row),
        'complete common integer affine matrix before conversion',
    )
    C = [[int(x) for x in row] for row in rational_C]
    Delta = C[0][0] * C[1][1] - C[0][1] * C[1][0]
    ck(
        F(Delta, common**2) == determinant,
        'complete integer original affine image determinant',
    )
    odd_Delta = abs(Delta) >> v2(Delta)
    floor = F(min(dat['b'][:61]), 2) * 9 / (Q**59 * odd_Delta)
    ck(
        v2(Delta) == 835 and bits(floor) == 837,
        'whole-kernel native price lower including all content',
    )
    for report in reports.values():
        ck(
            odd_Delta % int(report['odd_image_content']) == 0,
            'primitive image content divides complete determinant',
        )
        ck(
            F(report['endpoint_bill']) / F(2) ** report['formal_precision'] >= floor,
            'full native-paid determinant lower',
        )

    def lift(c: F, d: F) -> list[F]:
        xx = (c * bv - d * av) / determinant
        yy = (d * au - c * bu) / determinant
        row = [xx * a + yy * b for a, b in zip(u, v)]
        ck(
            dot(row, dat['A'][:61]) / 2 == c and dot(row, dat['B'][:61]) / 2 == d,
            'complete prescribed original affine image',
        )
        return row

    source_zero = lift(F(1), F(-dat['n']))
    zero_norm = sum(abs(x) * wt for x, wt in zip(source_zero, weights))
    ck(bits(zero_norm) == 2818, 'complete source-zero correction price bracket')
    tstar = (dot(rrow, dat['A'][:61]) / 2) / value
    unit = []
    for precision in sorted({835, 1355, 2085, 2500, 3000, 3500, bits(zero_norm) + 20}):
        target = 2**precision * tstar
        near = target.numerator // target.denominator
        candidates = [z for z in range(near - 2, near + 4) if z % 2]
        slope = min(candidates, key=lambda z: abs(z - target))
        intercept = 2**precision - slope * dat['n']
        row = lift(F(slope), F(intercept))
        bill = price(dat, row)
        ck(
            bill['K'] == precision and bill['odd_endpoint'] == '1',
            'exact primitive unit endpoint at the unchanged original',
        )
        ratio = F(bill['endpoint_bill']) / 2**precision
        ck(
            norm <= ratio <= norm + zero_norm / 2**precision,
            'complete dyadic rounding bound',
        )
        ck(
            odd_Delta % int(bill['odd_image_content']) == 0
            and F(bill['endpoint_bill']) / F(2) ** bill['formal_precision'] >= floor,
            'unit repair pays entire native price',
        )
        unit.append(
            {
                'precision': precision,
                'slope': str(slope),
                'intercept': str(intercept),
                'paid': bill,
                'ratio': str(ratio),
            }
        )
        print(
            'unit precision',
            precision,
            'formal',
            bill['formal_precision'],
            'price bits',
            bill['paid_bits'],
            'real ratio log2 bracket',
            bits(ratio),
            'near real',
            ratio - norm < F(1, 100000),
            flush=True,
        )
    # A native one-degree enlargement already has a full zero-image space.
    extended_H = [[dat['h'][j + i] for i in range(62)] for j in range(58)]
    extended_den = 36 * Q**61
    extended_rational = [
        [extended_den * x / 2 for x in dat[key][:62]] for key in ('A', 'B')
    ]
    ck(
        all(x.denominator == 1 for row in extended_rational for x in row),
        'entire original affine image at the enlarged native degree',
    )
    extended_C = [[int(x) for x in row] for row in extended_rational]
    augmented = fmpz_mat(extended_H + extended_C)
    ck(
        fmpz_mat(extended_H).rank() == 58 and augmented.rank() == 60,
        'native degree61 has kernel rank4 and zero-image rank2',
    )
    zero_basis, zero_rank = augmented.nullspace()
    zz = [int(zero_basis[i, 0]) for i in range(62)]
    zz_content = gcd(*zz)
    zz = [x // zz_content for x in zz]
    uu = [*u, 0]
    minors = gcd(
        *(uu[i] * zz[j] - uu[j] * zz[i] for i, j in combinations(range(62), 2))
    )
    ck(
        zero_rank == 2 and minors == 1 and gcd(*zz) == 1,
        'native enlarged kernel contains a saturated useful/zero pair',
    )
    ck(
        all(dot(row, zz) == 0 for row in extended_H + extended_C),
        'every native sign and both affine images vanish on the zero row',
    )
    useful_image = [int(dot(row, uu)) for row in extended_C]
    for scale in (1, 3, 17):
        enlarged = [scale * x + y for x, y in zip(uu, zz)]
        image = [int(dot(row, enlarged)) for row in extended_C]
        ck(
            gcd(*enlarged) == 1 and all(dot(row, enlarged) == 0 for row in extended_H),
            'primitive useful row in the entire enlarged native contact',
        )
        ck(
            image == [scale * x for x in useful_image]
            and gcd(*image) == scale * gcd(*useful_image),
            'native zero-image correction permits growing full image content',
        )
    ck(
        dat['n'].bit_length() == 1355 and F(dat['n'], 2**835) >= 2**519,
        'original nonconstant pair price at the unchanged 119-sign ceiling',
    )
    result = {
        'source': str(dat['n']),
        'enlarged_zero_row': list(map(str, zz)),
        'enlarged_minor_gcd': minors,
        'source_bits': dat['n'].bit_length(),
        'plucker': dat['plucker'],
        'E_gcd': str(g),
        'E_gcd_over_conductor': str(F(g, Q**59)),
        'E_gcd_odd_bits': (g >> v2(g)).bit_length(),
        'bezout': [str(x), str(y)],
        'zero_parameters': [str(e1 // g), str(-e0 // g)],
        'minimizing_k': str(kbest),
        'unit_row': list(map(str, best)),
        'zero_row': list(map(str, zero)),
        'real_minimum': str(norm),
        'real_parameters': [str(a), str(b)],
        'real_dual': list(map(str, sigma)),
        'source_zero_norm': str(zero_norm),
        'source_zero_norm_bits': bits(zero_norm),
        'affine_image_determinant': str(determinant),
        'integer_image': C,
        'integer_image_determinant': str(Delta),
        'odd_determinant': str(odd_Delta),
        'native_price_floor': str(floor),
        'native_price_floor_bits': bits(floor),
        'unit': unit,
        'reports': reports,
    }
    print(
        'source bits',
        result['source_bits'],
        'saturation',
        dat['plucker'],
        'least-image/conductor',
        result['E_gcd_over_conductor'],
        'real minimum',
        float(norm),
        flush=True,
    )
    for name, r in reports.items():
        print(
            name,
            {
                key: r.get(key)
                for key in (
                    'row_bits',
                    'formal_precision',
                    'K',
                    'odd_bits',
                    'paid_bits',
                    'endpoint_paid_bits',
                    'pair_paid_bits',
                )
            },
            flush=True,
        )
    # Rank three needs a new argument: a zero-image primitive coordinate
    # makes the image content unbounded even for an identity image minor.
    for m in range(2, 21):
        primitive = [m, m, 1]
        ck(
            gcd(*primitive) == 1 and gcd(*primitive[:2]) == m,
            'rank-three zero-image control defeats the rank-two content bound',
        )
    print(
        'Complete rank-two native source price and least-image coset pass.', flush=True
    )
    return result
