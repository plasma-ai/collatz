"""Check exact finite witnesses for primitive images and carry-kernel repairs.

Run from the repository root with uv run --no-sync python and this path.
All verdicts use exact integers or rational numbers, including surplus
intervals. No files are written. Expected runtime: seconds to a few minutes.
The finite checks neither realize an infinite word nor prove a cofinal bound.
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

import flint
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from core import (affine, axes, coefficients, convolution, depth_word,
                  direction_columns, full_kernel, gram_schmidt, initial_image, is_full_kernel,
                  kernel, margin_between, pow2, prefix, residue, rows_of,
                  same_lattice, v2, valuation_minimum, word)

CHECK = Checker()
WORDS = {kind: word(kind) for kind in ('tm', 'ramp', 'burst', 'density', 'irregular')}


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ArithmeticError(name)


def asset(name):
    return json.loads((HERE / 'assets' / (name + '.json')).read_text())


def small_counterexamples():
    letters = depth_word([1, 2, 1] + list(range(4, 70)))
    f = coefficients(letters, 80)
    rho = residue(letters, 80)
    basis = kernel(f, 3, 6)
    nu, _ = valuation_minimum(basis, f, 3, rho, 80)
    require('degree-three full kernel minimum is eight', nu == 8)
    require('degree-three full integer basis', same_lattice(basis, [[0, -1, 2, 2], [1, -1, 2, -2]]))
    expected = [([0, -1, 2, 2], (22, 4), 2, (11, 13), 8),
                ([-1, 0, 0, 4], (5, -34), 1, (5, -29), 9),
                ([1, -2, 4, 0], (39, 42), 3, (13, 27), 10)]
    for p, raw, content, primitive, exact in expected:
        a, b, _ = affine(p, f)
        require(f'degree-three raw and primitive form {primitive}',
                (a, b) == raw and math.gcd(a, b) == content and
                (a // content, (a + b) // content) == primitive and
                v2((a * rho + b) % 2**80) == exact)
    lifts, _ = axes(basis)
    vals = [v2((affine(p, f)[0] * rho + affine(p, f)[1]) % 2**80) for p in lifts]
    require('both primitive coordinate lifts miss the minimum bit', sorted(vals) == [9, 10])

    letters = depth_word([1, 1, 3, 2] + list(range(5, 70)))
    f = coefficients(letters, 80)
    rho = residue(letters, 80)
    basis = kernel(f, 6, 11)
    explicit = [[1, 0, -2, 0, 4, 0, 0], [0, -1, -1, 0, 2, 0, 4], [-1, 1, 0, -2, 0, 4, 0]]
    require('two-term cancellation complete kernel', same_lattice(basis, explicit))
    tau = v2(math.gcd(*(convolution(p, f, 11)[11] for p in basis)))
    p = explicit[0]
    a, b, _ = affine(p, f)
    tail = convolution(p, f, 18)
    require('first-coefficient parity predicts sixteen but exact valuation is eighteen',
            tau == 5 and [tail[k] for k in (11, 12, 14, 16, 18)] == [32, 16, -32, 64, 32]
            and v2((a * rho + b) % 2**80) == 18)


def verify_kernels():
    result = {}
    for rec in asset('full_kernels'):
        kind, n, N, basis = rec['kind'], rec['n'], rec['N'], rec['basis']
        bits = 4 * n + 256
        f = coefficients(WORDS[kind], bits)
        rho = residue(WORDS[kind], bits)
        rows = [[f.get(k - i, 0) for i in range(n + 1)] for k in range(n + 1, N)]
        require(f'{kind} n={n}: retained basis is the complete integer kernel', is_full_kernel(rows, basis, n + 1))
        nu, values = valuation_minimum(basis, f, n, rho, bits)
        require(f'{kind} n={n}: exact finite minimum valuation', nu == rec['nu'] and nu < bits)
        result[kind, n] = dict(rec, f=f, rho=rho, bits=bits, values=values)
    tm = result['tm', 20]
    burst = result['burst', 20]
    for rec, degrees, expected in [(tm, (67, 68), (8, 7)), (burst, (43, 44), (24, 12))]:
        observed = tuple(v2(math.gcd(*(convolution(p, rec['f'], k)[k] for p in rec['basis']))) for k in degrees)
        require(f"{rec['kind']}: tail coefficient valuation drops", observed == expected)
    require('burst degree-38 tail coefficient vanishes on full kernel', all(convolution(p, burst['f'], 38)[38] == 0 for p in burst['basis']))
    return result


def weighted_witnesses(kernels):
    records = asset('weighted_polynomials')
    required = {(kind, n) for kind in WORDS for n in (40, 80, 120, 200)}
    require('weighted witness grid is exact', {(r['kind'], r['n']) for r in records} == required and len(records) == len(required))
    for rec in records:
        kind, n, p = rec['kind'], rec['n'], rec['polynomial']
        N, bits = (19 * n + 5) // 10, 4 * n + 256
        f, rho = coefficients(WORDS[kind], bits), residue(WORDS[kind], bits)
        product = convolution(p, f, N - 1)
        a, b, norm = affine(p, f)
        nu = v2((a * rho + b) % 2**bits)
        g = math.gcd(a, b)
        require(f'{kind} n={n}: retained weighted certificate', len(p) == n + 1 and
                all(product[k] == 0 for k in range(n + 1, N)) and
                nu == rec['valuation'] and pow2(nu) > norm * pow2(rec['floor_bits']) and g > 0)
        retained = kernels.get((kind, n))
        if retained is not None:
            minimum = retained['nu']
        else:
            full = kernel(f, n, N)
            minimum, _ = valuation_minimum(full, f, n, rho, bits)
        require(f'{kind} n={n}: witness carries full-kernel minimum bit', nu == minimum)


def window_witnesses():
    letters = WORDS['tm']
    bits = 9000
    rho = (residue(letters, bits) - 1) % 2**bits
    start = next(t + 1 for t, letter in enumerate(letters) if letter == 0 and letters[:t + 1].count(0) == 40)
    require('binary-digit anchor 40 is clock 1370', start == 1370)
    image = initial_image(letters, start, 4, 2, 71)
    image_hnf = rows_of(flint.fmpz_mat(image).hnf())
    o = sum(letters[:start])
    require('nominal image precision and slope bound', len(image_hnf) == 2 and
            all((u * rho + v) % 2**1938 == 0 for u, v in image) and
            3**o > 2**(1938 + 170))
    expected = {4000: (4000, 880, 881), 8000: (8002, 2884, 2885)}
    records = asset('window_directions')
    require('both extra-precision witnesses retained', {r['requested'] for r in records} == set(expected))
    for rec in records:
        u, v, g = rec['primitive_U'], rec['primitive_V'], rec['raw_content']
        exact, low, high = expected[rec['requested']]
        require(f"same image at precision {rec['requested']}",
                same_lattice(image_hnf, image_hnf + [[g * u, g * v]]) and
                math.gcd(u, v) == 1 and g > 0 and g % 3 != 0 and abs(u) >= 2 and
                v2((u * rho + v) % 2**bits) == exact and
                margin_between(exact, abs(u) + abs(v), low, high))
    # The terminal numerator's common factor is removed exactly, not a gain.
    factor = 3**70
    require('terminal and initial image directions normalize identically',
            all(math.gcd(factor * u, factor * v) == factor * math.gcd(u, v) for u, v in image))


def preimage_witnesses():
    records = asset('preimage_lattices')
    require('42 distinct directional preimage witnesses', len(records) == 42 and len({(r['anchor'], r['r'], r['k'], r['L'], r['direction']) for r in records}) == 42)
    letters = WORDS['tm']
    zeros = [t for t, b in enumerate(letters) if b == 0]
    for rec in records:
        anchor, r, k, length = (rec[x] for x in ('anchor', 'r', 'k', 'L'))
        start = zeros[anchor - 1] + 1
        rows, columns = direction_columns(letters, start, r, k, length)
        u, v = rec['primitive_pair']
        full = full_kernel(rows + [[v * a - u * b for a, b in columns]], r)
        basis = rec['basis']
        lower = min(gram_schmidt(basis))
        growth = Fraction(3**((length - 1) * k), 2**(length * k))
        require(f"anchor {anchor}, r={r}, k={k}, direction {rec['direction']}: every preimage exceeds box",
                math.gcd(u, v) == 1 and same_lattice(basis, full) and
                lower == Fraction(*rec['exact_lower_squared']) and lower > r * (growth / 4)**2)


def module_witnesses():
    records = asset('module_rows')
    require('module row grid is exact', len(records) == 15 and
            {(r['kind'], r['n']) for r in records} == {(k, n) for k in WORDS for n in (40, 80, 120)})
    for rec in records:
        kind, n, N = rec['kind'], rec['n'], rec['N']
        bits = 4 * n + 256
        f, rho = coefficients(WORDS[kind], bits), residue(WORDS[kind], bits)
        pairs, images, nominal, exact = [], [], [], []
        for row in rec['generators']:
            p, b, d = row['P'], row['B'], row['degree']
            pp, bb = flint.fmpz_poly(p), flint.fmpz_poly(b)
            residual = pp * flint.fmpz_poly([f.get(i, 0) for i in range(N)]) - bb
            require(f'{kind} n={n}: primitive polynomial module row of degree {d}',
                    max(pp.degree(), bb.degree()) == d and math.gcd(*(p + b)) == 1 and all(residual[i] == 0 for i in range(N)))
            a = sum(x * 2**i * 3**(d - i) for i, x in enumerate(p))
            beta = sum(x * 2**i * 3**(d - i) for i, x in enumerate(b))
            g = math.gcd(a, beta)
            u, v = a // g, (a + beta) // g
            precision = v2((a * rho + beta) % 2**bits)
            require(f'{kind} n={n}: full projected content, finite valuation and root',
                    [u, v] == row['primitive_pair'] and math.gcd(u, v) == 1 and u * v > 0 and precision is not None)
            nominal.append((N - v2(g), abs(u) + abs(v)))
            exact.append((precision - v2(g), abs(u) + abs(v)))
            pairs.append((pp, bb))
            images.append((a, beta))
        determinant = pairs[0][0] * pairs[1][1] - pairs[1][0] * pairs[0][1]
        C = int(determinant[N])
        require(f'{kind} n={n}: degree sum and exact polynomial/image determinant',
                rec['degrees'] == [row['degree'] for row in rec['generators']] and
                sum(rec['degrees']) == N and determinant.degree() == N and C != 0 and
                all(determinant[i] == 0 for i in range(N)) and
                images[0][0] * images[1][1] - images[1][0] * images[0][1] == C * 2**N and
                pairs[0][1].degree() >= pairs[0][0].degree() and pairs[1][0].degree() > pairs[1][1].degree())
        if n == 120:
            low = {'tm': -59, 'ramp': -32, 'burst': -819, 'density': -952, 'irregular': -644}[kind]
            ratio = min(pow2(v) / h for v, h in nominal)
            require(f'{kind}: nominal pair margin interval', pow2(low) < ratio < pow2(low + 1))
            if kind in ('tm', 'burst'):
                lows = {'tm': [-43, -45], 'burst': [-727, -729]}[kind]
                require(f'{kind}: exact valuation still has insufficient height', all(margin_between(v, h, low, low + 1) for (v, h), low in zip(exact, lows)))
        if kind == 'burst' and n == 40:
            require('one-row degree interval and rank-one primitive form',
                    rec['degrees'] == [44, 32] and rec['generators'][1]['primitive_pair'] == [335035089649, 384174310129] and
                    sum(max(0, n - d + 1) for d in rec['degrees']) == 9 and margin_between(*exact[1], 56, 57))


def volume_witnesses(kernels):
    lows = {'tm': (-167, -167), 'ramp': (-78, -78), 'burst': (-1362, -1361),
            'density': (-1847, -1843), 'irregular': (-1121, -1120)}
    for kind in WORDS:
        rec = kernels[kind, 200]
        basis, nu, n = rec['basis'], rec['nu'], rec['n']
        r = len(basis)
        weights = [2**i * 3**(n - i) for i in range(n + 1)]
        weighted = flint.fmpz_mat([[p[i] * weights[i] for i in range(n + 1)] for p in basis])
        determinant = int((weighted * weighted.transpose()).det())
        column_gcd = [math.gcd(*(p[i] for p in basis)) for i in range(n + 1)]
        for variant in (0, 1):
            order = list(range(n + 1)) if variant == 0 else sorted(range(n + 1), key=lambda i: weights[i] * column_gcd[i], reverse=True)
            reduced, rank = flint.fmpq_mat([[p[i] for i in order] for p in basis]).rref()
            selected = [order[next(i for i in range(n + 1) if reduced[j, i])] for j in range(rank)]
            B = flint.fmpq_mat([[p[i] for i in selected] for p in basis])
            adj = B.inv() * int(B.det())
            gcds = [math.gcd(*(int(adj[j, i]) for i in range(r))) for j in range(r)]
            lower = min(gcds[j] * math.prod(weights[i] for i in selected if i != selected[j]) for j in range(r))
            square_ratio = pow2(2 * nu) * lower**2 / ((n + 1) * determinant)
            low = lows[kind][variant]
            require(f'{kind}: volume bound variant {variant} exact interval', rank == r and pow2(2 * low) < square_ratio < pow2(2 * (low + 1)))


def saturation_witnesses(kernels):
    for kind, expected_two in [('density', 96), ('irregular', 111)]:
        rec = kernels[kind, 200]
        basis, n, nu = rec['basis'], rec['n'], rec['nu']
        r, bits = len(basis), rec['bits']
        lifted, free = axes(basis)
        F = flint.fmpz_mat(basis)
        B = flint.fmpq_mat([[p[i] for i in free] for p in basis])
        targets = flint.fmpq_mat([[p[i] for i in free] for p in lifted])
        rational = targets * B.inv()
        require(f'{kind}: axis coordinates integral in full kernel', all(rational[j, i].denominator == 1 for j in range(r) for i in range(r)))
        C = flint.fmpz_mat([[int(rational[j, i]) for i in range(r)] for j in range(r)])
        index = abs(int(C.det()))
        exponent, odd = v2(index), index >> v2(index)
        require(f'{kind}: exact coordinate index two-part', exponent == expected_two and C * F == flint.fmpz_mat(lifted))
        weights = [2**i * 3**(n - i) for i in range(n + 1)]
        for label, scale, determinant in [('two', odd, odd), ('odd', 2**exponent, 2**exponent)]:
            enlarged = rows_of(flint.fmpz_mat(rows_of(C) + [[scale * int(i == j) for i in range(r)] for j in range(r)]).hnf())
            coords = flint.fmpz_mat(enlarged)
            polynomials = coords * F
            weighted = flint.fmpz_mat([[int(polynomials[j, i]) * weights[i] for i in range(n + 1)] for j in range(r)])
            red, transform = weighted.lll(transform=True)
            ev = transform * coords * flint.fmpz_mat([[v] for v in rec['values']])
            vals = [v2(int(ev[j, 0]) % 2**bits) for j in range(r)]
            ratios = [pow2(vals[j]) / sum(abs(int(red[j, i])) for i in range(n + 1)) for j in range(r) if vals[j] is not None]
            threshold = -1900 if kind == 'density' else -1100
            require(f'{kind}: {label}-saturation index and selected-height comparison',
                    abs(int(coords.det())) == determinant and transform * weighted == red and abs(int(transform.det())) == 1 and
                    ((nu in vals and max(ratios) < pow2(threshold)) if label == 'two' else max(ratios) > pow2(110)))


def controls(kernels):
    for a, sign, seed, pattern, rank in [(3, 1, 1, [1, 0], 20), (3, -1, 5, [1, 1, 0], 19), (5, 1, 1, [1, 1, 0, 0, 0], 19)]:
        x = seed
        valid = True
        for b in pattern:
            valid = valid and x % 2 == b
            x = (a * x + sign) // 2 if b else x // 2
        letters = pattern * 150
        f = coefficients(letters, 50)
        basis = kernel(f, 20, 38)
        y = (a - 2) * seed + sign
        require(f'actual {a}x{sign:+d} cycle has only zero kernel certificates', valid and x == seed and len(basis) == rank and all(affine(p, f, 20, a, sign)[0] * y + affine(p, f, 20, a, sign)[1] == 0 for p in basis))
    require('seed-seven identity under bank substitution', all(Fraction(9 * (s - 7), 4096) == Fraction(9, 512) * (Fraction(s + 1, 8) - 1) for s in (1, 7, 15)))
    lows = {'tm': -62, 'ramp': -53, 'burst': 6, 'density': -26, 'irregular': -25}
    for kind in WORDS:
        rec = kernels[kind, 200]
        n, bits, basis = rec['n'], rec['bits'], rec['basis']
        rho = residue(WORDS[kind], bits, 5)
        values = []
        for p in basis:
            a, b, _ = affine(p, rec['f'], n, 5)
            values.append((a * rho + b) % 2**bits)
        weights = [2**i * 5**(n - i) for i in range(n + 1)]
        weighted = flint.fmpz_mat([[p[i] * weights[i] for i in range(n + 1)] for p in basis])
        red, transform = weighted.lll(transform=True)
        evals = transform * flint.fmpz_mat([[v] for v in values])
        ratios = []
        for j in range(red.nrows()):
            v = v2(int(evals[j, 0]) % 2**bits)
            if v is not None:
                ratios.append(pow2(v) / sum(abs(int(red[j, i])) for i in range(n + 1)))
        low = lows[kind]
        require(f'{kind}: multiplier-five weighted interval', transform * weighted == red and pow2(low) < max(ratios) < pow2(low + 1) and (kind != 'burst' or max(ratios) < 201))
    u = 1
    f = {}
    injections = {j * (j + 1) // 2: j for j in range(1, 31)}
    integral = True
    for k in range(1, 460):
        j = injections.get(k)
        c = 2**(j + 1) * (3 * u // 2**(j + 1) + 1) - 3 * u if j else 0
        integral = integral and (3 * u + c) % 2 == 0 and c >= 0
        u = (3 * u + c) // 2
        integral = integral and u > 0
        f[k] = c
    require('sparse positive integer control violates actual-word coefficient rule', integral and 1 + sum(f[k] for k in range(1, 4)) == 9)


def main():
    evidence_parser('Check finite primitive-image and global-kernel witnesses.', quick=False).parse_args()
    small_counterexamples()
    kernels = verify_kernels()
    weighted_witnesses(kernels)
    window_witnesses()
    preimage_witnesses()
    module_witnesses()
    volume_witnesses(kernels)
    saturation_witnesses(kernels)
    controls(kernels)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
