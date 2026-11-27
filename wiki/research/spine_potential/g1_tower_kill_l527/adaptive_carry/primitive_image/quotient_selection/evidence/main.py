"""Check exact quotient, root-coset, persistence and formal-H1 witnesses.

All verdicts use integers or rational arithmetic. The quotient optimizer
is not imported: primal and dual witnesses are checked against the full
coefficient constraint matrix. These are author checks, not tier reviews.
"""

import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

import flint

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.path.insert(0, str(HERE.parent.parent / 'evidence' / 'util'))
from core import affine, coefficients, kernel, pow2, residue, v2, word  # noqa: E402
from exact import dot, exact_cvp, nearest, online_module, orbit_word, rows, slow_word, split  # noqa: E402

CHECK = Checker()


def require(name, condition):
    CHECK.check(name, condition)
    if not condition:
        raise ArithmeticError(name)


def asset(name):
    return json.loads((HERE / 'assets' / name).read_text())


def setup(kind, n, N, seed=0):
    letters = (orbit_word(seed, 10000) if kind == 'real' else
               slow_word(1000)[0] if kind == 'balanced' else word(kind, 300))
    f = coefficients(letters, N + 1)
    weights = [2**i * 3**(n - i) for i in range(n + 1)]
    constraints = [[f.get(j - i, 0) for i in range(n + 1)] for j in range(n + 1, N)]
    beta = [sum(weights[j] * f.get(j - i, 0) for j in range(i, n + 1))
            for i in range(n + 1)]
    return letters, f, weights, constraints, beta


def rowspace(matrix, vector):
    def rational_matrix(data):
        return flint.fmpq_mat([[flint.fmpq(Q(x).numerator, Q(x).denominator) for x in r]
                              for r in data])
    return rational_matrix(matrix).rank() == rational_matrix(matrix + [vector]).rank()


def quotient_certificates():
    count = 0
    for filename in ('quotient_burst44.json', 'quotient_balanced80.json', 'quotient_real70.json'):
        a = asset(filename)
        letters, _, weights, constraints, beta = setup(a['kind'], a['n'], a['N'], a['seed'])
        bits = max(r['primitive_precision'] or 0 for r in a['results']) + 256
        rho = residue(letters, bits)
        for j, r in enumerate(a['results']):
            p, z = r['P'], r['target_y']
            alpha, constant = dot(p, weights), dot(p, beta)
            k = alpha // z[0] if z[0] else constant // z[1]
            value = (z[0] * (a['seed'] + 1) + z[1] if a['kind'] == 'real'
                     else (z[0] * rho + z[1]) % 2**bits)
            u, h = [Q(*x) for x in r['dual']], Q(*r['score'])
            good = (len(p) == len(weights) == len(u) and math.gcd(*z) == 1 and k > 0
                    and (alpha, constant) == (k * z[0], k * z[1])
                    and math.gcd(alpha, constant) == k
                    and v2(value) == r['primitive_precision']
                    and all(dot(t, p) == 0 for t in constraints)
                    and all(abs(x) <= 1 for x in u)
                    and sum(abs(x) * y for x, y in zip(p, weights)) == k * h
                    and sum(x * y * t for x, y, t in zip(p, weights, u)) == k * h
                    and rowspace(constraints + [weights, beta],
                                 [weights[i] * u[i] for i in range(len(p))]))
            require(f'{filename} direction {j}: full image, own bit and exact quotient dual', good)
            if a['kind'] == 'burst' and r['primitive_precision'] == 111:
                require('burst replacement has no integer root and weighted margin in (33,34)',
                        abs(z[0]) > 1 and pow2(33) < pow2(111) / h < pow2(34)
                        and z == [33351066815787343, -231585644268027904])
            count += 1
    require('fourteen quotient certificates', count == 14)


def width_certificates():
    for filename in ('width_seed7.json', 'width_real70.json'):
        a = asset(filename)
        _, _, weights, constraints, beta = setup('real', a['n'], a['N'], a['M'])
        Y = a['M'] + 1
        ell = [Y * x + y for x, y in zip(weights, beta)]
        p = [Q(*x) / w for x, w in zip(a['width_minimizer'], weights)]
        u, eta = [Q(*x) for x in a['width_dual']], Q(*a['eta'])
        require(filename + ': exact full-kernel width primal and dual',
                len(p) == len(weights) == len(u)
                and all(dot(t, p) == 0 for t in constraints)
                and dot(p, ell) == 1
                and sum(abs(x) * y for x, y in zip(p, weights)) == eta
                and all(abs(x) <= 1 for x in u)
                and rowspace(constraints, [u[i] * weights[i] - eta * ell[i]
                                           for i in range(len(p))]))
        alpha = dot(p, weights)
        levels = (12, 24, 48) if a['n'] == 4 else (32, 64, 96)
        for j in levels:
            first = nearest(2**j * alpha)
            z = (first, 2**j - Y * first)
            g = math.gcd(*z)
            require(f'{filename} dyadic {j}: exact value and full primitive division',
                    dot(z, (Y, 1)) == 2**j and g > 0 and g & (g - 1) == 0
                    and v2(dot(z, (Y, 1)) // g) == j - v2(g))
            if a['n'] == 4 and j == 12:
                require('seed-seven dyadic primitive precision is 3, not 12', j - v2(g) == 3)
        if a['n'] == 4:
            require('seed-seven exact width', eta == Q(565421, 4128768))
        else:
            require('realized degree-70 width lies between binary logs 24 and 25',
                    pow2(24) < 1 / eta < pow2(25))


def root_cosets():
    for a in asset('cosets.json'):
        n, N, Y = a['n'], a['N'], a['Y']
        letters, f, weights, constraints, beta = setup('real', n, N, Y - 1)
        basis = kernel(f, n, N)
        images = [(dot(p, weights), dot(p, beta)) for p in basis]
        nu = v2(math.gcd(*(u * Y + v for u, v in images)))
        t = [i for i, bit in enumerate(letters) if bit][n]
        x, seen = Y - 1, set()
        distinct = True
        for bit in letters[:t + 1]:
            distinct = distinct and x not in seen and x % 2 == bit and x > 0
            seen.add(x)
            x = (3 * x + 1) // 2 if bit else x // 2
        C = Y * (t + 1)
        threshold = Q(2**nu, C)
        short, primitive = a['short_root_poly'], a['primitive_root_lift']
        pair_short = (dot(short, weights), dot(short, beta))
        require(f'seed {Y-1} n{n}: full kernel, distinct original orbit and short forced root',
                distinct and flint.fmpz_mat(images).rank() == 2 and nu == a['nu']
                and all(dot(r, short) == dot(r, primitive) == 0 for r in constraints)
                and pair_short[0] != 0 and pair_short[0] * Y + pair_short[1] == 0
                and (dot(primitive, weights), dot(primitive, beta)) == (1, -Y)
                and sum(abs(p) * w for p, w in zip(short, weights)) < threshold)
        # Split the already computed small kernel twice. A second ambient
        # HNF at degree n-1 can create much larger intermediate integers.
        weighted = flint.fmpz_mat([[p * w for p, w in zip(row, weights)] for row in basis])
        reduced, transform = weighted.lll(transform=True)
        if transform * weighted != reduced:
            raise ArithmeticError('weighted reduction equation')
        values = transform * flint.fmpz_mat([[u * Y + v] for u, v in images])
        _, _, root = split(reduced, [int(values[i, 0]) for i in range(values.nrows())])
        g, _, double = split(root, [sum(row) for row in rows(root)])
        require(f'seed {Y-1} n{n}: full root and double-zero lattice split', abs(g) == 1)
        double_zero = rows(double)
        minimum, closest = exact_cvp([p * w for p, w in zip(primitive, weights)], double_zero)
        require(f'seed {Y-1} n{n}: complete primitive coset minimum exceeds forcing threshold',
                minimum == a['minimum_squared'] and minimum > threshold**2
                and all(v % w == 0 for v, w in zip(closest, weights))
                and (sum(closest), dot([v // w for v, w in zip(closest, weights)], beta)) == (1, -Y))


def small_quotients():
    data = asset('small_quotients.json')
    for a in data:
        n, N, Y = a['n'], a['N'], a['seed'] + 1
        _, f, weights, _, beta = setup('real', n, N, Y - 1)
        basis = kernel(f, n, N)
        weighted = flint.fmpz_mat([[x * w for x, w in zip(p, weights)] for p in basis])
        values = [sum(r) * Y + dot(p, beta) for r, p in zip(rows(weighted), basis)]
        _, _, root = split(weighted, values)
        g, s, double = split(root, [sum(r) for r in rows(root)])
        if double.nrows() != 1:
            raise ArithmeticError('small quotient no longer has one-dimensional fiber')
        d = rows(double)[0]
        breaks = [-Q(x, y) for x, y in zip(s, d) if y]
        cost = lambda t: sum(abs(x + t * y) for x, y in zip(s, d))
        continuous = min(map(cost, breaks)) / abs(g)
        ints = {z for t in breaks for z in (t.numerator // t.denominator,
                                            t.numerator // t.denominator + 1)}
        integral = min(map(cost, ints))
        alpha, constant, norm = affine(a['P'], f, n)
        require(f'seed {Y-1} n{n} small quotient and integral coset exact minima',
                continuous == Q(*a['normalized_cost']) and integral == a['primitive_integral_l1_cost']
                and alpha * Y + constant == 0 and Q(norm, abs(alpha)) == continuous)
    require('eleven small rational/integer quotient separations', len(data) == 11)


def persistence():
    grouped = {}
    for a in asset('recurrences.json'):
        n, N, Y = a['n'], a['N'], a['Y']
        x, e, W = Y - 1, 0, []
        while len(W) <= N:
            if x % 2:
                W.append(2**e * (x + 1) // 2)
                x = (3 * x + 1) // 2
            else:
                x //= 2
                e += 1
        p = a['short_root_poly']
        value = lambda k: sum(p[i] * W[k - i] for i in range(len(p)))
        require(f'seed {Y-1} n{n}: exact recurrence interval and immediate failure',
                all(value(k) == 0 for k in range(n, N)) and value(N) != 0)
        grouped.setdefault(Y, []).append(a)
    for Y, aa in grouped.items():
        a, b = aa
        p, q = flint.fmpz_poly(a['short_root_poly']), flint.fmpz_poly(b['short_root_poly'])
        low = max(a['n'] + q.degree() - 1, b['n'] + p.degree() - 1)
        high = min(a['N'], b['N']) - 1
        require(f'seed {Y-1}: coprime recurrences have empty degree-based overlap',
                p.gcd(q).degree() == 0 and low > high
                and (low, high) == ((149, 132) if Y == 63728128 else (299, 265)))


def slow_control():
    letters, anchors = slow_word(5000)
    good = True
    power = Q(1)
    for i, (t, d, g, D, G) in enumerate(anchors):
        good = good and power == Q(3**D, 2**(D + G))
        good = good and Q(i + 1, 4) < power**2 < 4 * (i + 1)
        if i + 1 < len(anchors):
            nt, nd, ng, nD, nG = anchors[i + 1]
            good = good and 3 * nd - 2 * nt < 3 * d - 2 * t and 3 * nd - 2 * g >= d
        new_power = power * Q(3**d, 2**(d + g))
        increment = (1 - Q(1, 2**g)) / new_power
        good = good and Q(1, 16 * (i + 2)) < increment**2 < Q(4, i + 2)
        power = new_power
    require('slow H1 exact floor, anchor score, clearance and real growth bounds', good)
    levels = [40, 80, 160, 320, 640, 1280, 2560, 5120]
    endpoints = {k for n in levels for k in ((19 * n + 5) // 10 - 1 - n, (19 * n + 5) // 10 - 1)}
    f = coefficients(letters, max(endpoints) + 2)
    vals, acc = {}, 0
    for j in range(max(endpoints) + 1):
        acc = 3 * acc + 2**j * f.get(j, 0)
        if j in endpoints:
            vals[j] = 16 + Q(acc, 3**j)
    lowers = [129, 113, 206, 185, 309, 234, 347, 331]
    for n, lower in zip(levels, lowers):
        N = (19 * n + 5) // 10
        eps = vals[N - 1] / vals[N - 1 - n] - 1
        require(f'slow formal H1 n{n}: rational carry ratio interval', Q(lower, 1000) < eps < Q(lower + 1, 1000))


def hankel():
    total, deep = 0, 0
    for kind, expected_zeros, low in [('tm', 28, 8), ('burst', 29, 16), ('real', 19, 10)]:
        letters = orbit_word(63728127, 3000) if kind == 'real' else word(kind, 100)
        f = coefficients(letters, 301)
        rho = 63728128 if kind == 'real' else residue(letters, 2000)
        bs, acc = [], 0
        for j in range(300):
            acc = 3 * acc + 2**j * f.get(j, 0)
            bs.append(acc)
        zeros, ratios = 0, []
        for m in (2, 3, 4, 6, 8):
            for s in (0, 4, 10, 16, 24, 40, 60):
                dets = [int(flint.fmpz_mat([[Y * 3**(s + i + j) + bs[s + i + j]
                                          for j in range(m)] for i in range(m)]).det()) for Y in (0, 1, 2)]
                v, u = dets[0], dets[1] - dets[0]
                if dets[2] != v + 2 * u:
                    raise ArithmeticError('Hankel affine identity')
                content = math.gcd(u, v)
                if content == 0:
                    zeros += 1
                else:
                    U, V = u // content, v // content
                    value = (U * rho + V) % 2**2000
                    if value:
                        ratios.append(pow2(v2(value)) / (abs(U) + abs(V)))
                    if all(f.get(j, 0) == 0 for j in range(s + m, s + 2 * m - 1)):
                        factor = (-1)**(m * (m - 1) // 2) * f.get(s + m - 1, 0)**(m - 1)
                        factor *= 2**(m * (s + m) - (s + m) - (m - 1))
                        if (u, v) != (factor * 3**(s + m - 1), factor * bs[s + m - 1]):
                            raise ArithmeticError('single-run Hankel identity')
                        deep += 1
                total += 1
        require(f'{kind}: affine Hankel zero count and sampled margin interval',
                zeros == expected_zeros and pow2(low) < max(ratios) < pow2(low + 1))
    require('complete Hankel grid and nonzero single-run identities', total == 105 and deep == 5)


def one_row():
    letters = word('burst', 300)
    rho = residue(letters, 800)
    for n, raw_bit in zip(range(32, 44, 2), (96, 96, 96, 96, 100, 104)):
        N = (19 * n + 5) // 10
        f = coefficients(letters, N + 1)
        basis = kernel(f, n, N)
        pairs = [affine(p, f, n)[:2] for p in basis]
        directions = set()
        for u, v in pairs:
            g = math.gcd(u, v)
            if g:
                z = (u // g, (u + v) // g)
                directions.add(z if z[0] > 0 else (-z[0], -z[1]))
        minimum = v2(math.gcd(*((u * rho + v) % 2**800 for u, v in pairs)))
        z = (335035089649, 384174310129)
        require(f'burst n{n}: complete rank-one image and primitive precision 96',
                directions == {z} and minimum == raw_bit
                and v2((z[0] * (rho - 1) + z[1]) % 2**800) == 96)
    _, f, _, _, _ = setup('burst', 44, 84)
    require('burst n44: complete image returns to rank two',
            flint.fmpz_mat([affine(p, f, 44)[:2] for p in kernel(f, 44, 84)]).rank() == 2)


def transitions_and_controls():
    for kind, cutoff, lows in [('tm', 320, [-118, -116]), ('burst', 180, [-545, -538]),
                               ('real', 180, [-515, -503]), ('balanced', 320, [-269, -260])]:
        letters, f, _, _, _ = setup(kind, 1, cutoff + 1, 63728127)
        basis, injections = online_module(f, cutoff)
        if kind == 'tm':
            require('odd discrepancy replenishment at a zero binary-ramp coefficient',
                    f.get(26, 0) == 0 and injections[26] == (3, -16, 1, 2**24, 3 * 2**24))
        if kind == 'burst':
            require('first shallow-burst odd replenishment',
                    min(injections) == 48 and injections[48][:3] == (4295032833, 256, 1))
        bits = 6 * cutoff + 512
        rho = residue(letters, bits)
        ratios = []
        for row in basis:
            d = max(p.degree() for p in row)
            ww = [2**i * 3**(d - i) for i in range(d + 1)]
            alpha, beta = [sum(int(p[i]) * ww[i] for i in range(d + 1)) for p in row]
            g = math.gcd(alpha, beta)
            val = alpha * 63728128 + beta if kind == 'real' else (alpha * rho + beta) % 2**bits
            if val == 0:
                raise ArithmeticError('canonical finite row has uncertified bit')
            norm = sum(abs(int(row[0][i])) * ww[i] for i in range(d + 1))
            ratios.append(pow2(v2(val)) * (g >> v2(g)) / norm)
        require(f'{kind} order{cutoff}: complete transitions and canonical finite height intervals',
                all(pow2(low) < ratio < pow2(low + 1) for ratio, low in zip(sorted(ratios), lows)))
    for a, sign, seed, pattern in [(3, 1, 1, [1, 0]), (3, -1, 5, [1, 1, 0]),
                                   (5, 1, 1, [1, 1, 0, 0, 0])]:
        x, valid = seed, True
        for bit in pattern:
            valid = valid and x % 2 == bit
            x = (a * x + sign) // 2 if bit else x // 2
        f = coefficients(pattern * 100, 40)
        Y = (a - 2) * seed + sign
        evaluations = [affine(p, f, 20, a, sign) for p in kernel(f, 20, 38)]
        require(f'actual {a}x{sign:+d} cycle retains admissible zero certificates',
                valid and x == seed and all(u * Y + v == 0 for u, v, _ in evaluations)
                and (a != 5 or Y % 3 == 1))
    a = asset('root_replacements.json')
    n, N, Y = a['n'], a['N'], a['Y']
    _, f, weights, constraints, beta = setup('real', n, N, Y - 1)
    for r, precision in zip(a['rows'], (200, 201)):
        p = r['P'] + [0] * (n + 1 - len(r['P']))
        b = r['B'] + [0] * (n + 1 - len(r['B']))
        alpha, constant = dot(p, weights), dot(b, weights)
        g = math.gcd(alpha, constant)
        u, v = alpha // g, constant // g
        determinant = v + Y * u
        require(f'forced-root independent replacement has exact primitive bit {precision}',
                all(dot(t, p) == 0 for t in constraints)
                and all(b[j] == sum(p[i] * f.get(j - i, 0) for i in range(j + 1))
                        for j in range(n + 1))
                and determinant != 0 and v2(determinant) == precision
                and v2(u * Y + v) == precision)


def main():
    evidence_parser('Verify primitive quotient selection and formal-H1 controls.', quick=False).parse_args()
    quotient_certificates()
    width_certificates()
    root_cosets()
    small_quotients()
    persistence()
    slow_control()
    hankel()
    one_row()
    transitions_and_controls()
    require('seed-seven root remains the original root',
            all(Q(9 * (s - 7), 4096) == Q(9, 512) * (Q(s + 1, 8) - 1) for s in (1, 7, 15)))
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
