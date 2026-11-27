"""Replay full native root-division fibers and literal H1 controls.

Domain: the complete native lattice at x0=27,n=24; three full coefficient
witnesses for its fixed quotient and a joint quotient; four direct
elimination pairs; the x0=62,n=9 cumulative transport; both cycle controls;
and 64 terms of each explicitly defined infinite formal H1 family.
Arithmetic: exact integers, rational numbers and unimodular integer HNF.
The checker reconstructs the complete image, not a selected input line.
No LLL search, cached success, claimed closest-vector optimum or floating
comparison is used. Finite checks support the accompanying prose proofs;
they prove neither an actual divergent H1 source nor a cofinal price.
Run from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L12298_native_source_root_division/evidence/main.py
The --quick option checks the same domain. Expected runtime: under a minute.
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'


def load(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def clean(p):
    p = [trim(q) for q in p]
    while p and not p[-1]:
        p.pop()
    return p


def add(a, b, scale=1):
    out = list(a) + [0] * max(0, len(b) - len(a))
    for i, v in enumerate(b):
        out[i] += scale * v
    return trim(out)


def conv(a, b, length=None):
    if length is None:
        length = max(0, len(a) + len(b) - 1) if a and b else 0
    out = [0] * length
    for i, v in enumerate(a[:length]):
        if v:
            for j, w in enumerate(b[:length - i]):
                out[i + j] += v * w
    return out


def multiply(a, b):
    out = [[] for _ in range(max(0, len(a) + len(b) - 1))]
    for i, p in enumerate(a):
        for j, q in enumerate(b):
            out[i + j] = add(out[i + j], conv(p, q))
    return clean(out)


def subtract(a, b):
    width = max(len(a), len(b))
    return clean([add(a[j] if j < len(a) else [],
                      b[j] if j < len(b) else [], -1)
                  for j in range(width)])


def powers(c, length, degree=4):
    out = [[1] + [0] * (length - 1)]
    for _ in range(degree):
        out.append(conv(out[-1], c, length))
    return out


def residual(q, c, length):
    fp = powers(c, length, max(0, len(q) - 1))
    out = [0] * length
    for a, b in zip(q, fp, strict=True):
        out = [v + w for v, w in zip(out, conv(a, b, length), strict=True)]
    return out


def cost(q):
    return sum(abs(v) for p in q[1:] for v in p)


def value(p, x):
    return sum(a * x**i for i, a in enumerate(p))


def image(q, scale):
    if any(len(trim(p)) > scale + 1 for p in q):
        raise ValueError('image scale does not clear all degrees')
    return [(-1)**j * sum(v * 2**i * 3**(scale - i)
                         for i, v in enumerate(trim(p)))
            for j, p in enumerate(q)]


def orbit_series(x, length):
    out, evens = [], 0
    for _ in range(length):
        before = evens
        while x % 2 == 0:
            x //= 2
            evens += 1
        out.append(2**evens - 2**before)
        x = (3 * x + 1) // 2
    return out


def valuation(x, prime):
    if not x:
        raise ValueError('valuation of zero is not finite')
    x, count = abs(x), 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def profile(c, n):
    fp = powers(c, len(c))
    mu = min(max(2 * n - 2, ell) + valuation(fp[j][ell], 2)
             for j in range(1, 5) for ell in range(n, len(c)) if fp[j][ell])
    if mu >= len(c):
        raise ValueError('prefix is too short to certify the infinite profile')
    return mu


def mass(c, source, n):
    s = max(Fraction(1), sum(Fraction(v * 2**i, 3**i)
                            for i, v in enumerate(c[:n])))
    return source**4 + s**4


def native(q, c, n):
    return (len(clean(q)) <= 5
            and all(len(trim(p)) <= n - (j > 0) for j, p in enumerate(q))
            and not any(residual(q, c, 2 * n - 2)))


def full_tuple(vector, c, n):
    q = [[0] * n] + [list(vector[j * (n - 1):(j + 1) * (n - 1)])
                         for j in range(4)]
    head = residual(q, c, n)
    q[0] = [-v for v in head]
    return q


def complete_image(c, n, check, label):
    width, order = 4 * (n - 1), 2 * n - 2
    fp = powers(c, order)
    rows = [[fp[j][ell - a] if ell >= a else 0
             for ell in range(n, order)]
            for j in range(1, 5) for a in range(n - 1)]
    transpose = fmpz_mat(rows)
    h, u = transpose.hnf(transform=True)
    check.check(label + ' unimodular full integer kernel',
                u * transpose == h and abs(int(u.det())) == 1)
    zero_rows = [i for i in range(width) if not any(h[i, j] for j in range(n - 2))]
    kernel = fmpz_mat([[u[i, j] for j in range(width)] for i in zero_rows])
    check.check(label + ' kernel rank', len(zero_rows) == width - int(transpose.rank()))
    ambient = []
    for i in range(width):
        e = [int(i == j) for j in range(width)]
        ambient.append(image(full_tuple(e, c, n), n - 1))
    images = (kernel * fmpz_mat(ambient)).hnf()
    return [[int(images[i, j]) for j in range(5)]
            for i in range(images.nrows()) if any(images[i, j] for j in range(5))]


def check_source_root(check):
    r = load('source_root')
    c, n, source = r['c'], r['n'], r['C']
    check.check('unchanged source and normal order',
                r['x0'] == 27 and source == 28 and n == 24 and r['N'] == 46
                and orbit_series(r['x0'], len(c)) == c)
    basis = complete_image(c, n, check, 'source27 n24')
    divisor = math.gcd(*(value(p, source) for p in basis))
    check.check('complete original image HNF and value gcd',
                basis == r['full_image_basis'] and divisor == 2**51
                and profile(c, n) == 50)
    q, original, quotient = r['root_Q'], r['root_image'], r['quotient']
    check.check('complete cost315 root contact and original image',
                native(q, c, n) and cost(q) == r['root_cost'] == 315
                and image(q, n - 1) == original and value(original, source) == 0)
    check.check('exact integral root division including all content',
                conv([-source, 1], quotient) == original
                and math.gcd(*original) == math.gcd(*quotient) == 24
                and value(quotient, source) == r['quotient_at_C'] == 2**10 * 360923031)
    multiplier, lift = r['minimum_multiplier'], r['lift_Q']
    check.check('minimum multiplier lower bound and complete attaining lift',
                multiplier == divisor // math.gcd(divisor, value(quotient, source)) == 2**41
                and native(lift, c, n)
                and image(lift, n - 1) == [multiplier * v for v in quotient] + [0]
                and cost(lift) == r['lift_cost_upper'] == 845324957446)
    primitive = [v // 24 for v in quotient]
    check.check('primitive quotient retains the binary and ternary obstructions',
                valuation(value(primitive, source), 2) == 7
                and primitive[3] == 304177 and primitive[3] % 3 != 0
                and r['primitive_minimum_multiplier'] == 3 * 2**44 == 24 * multiplier)
    lower = abs(multiplier * value(quotient, source)) / (3**(n - 1) * mass(c, source, n))
    check.check('every fixed-quotient integral lift pays the complete head bound',
                lower == Fraction(r['every_lift_cost_lower'])
                and 14045006 < lower < 14045007)
    joint = r['joint_pair']
    jp, jr = image(joint['P'], n - 1), image(joint['R'], n - 1)
    check.check('both jointly selected contacts are complete native tuples',
                native(joint['P'], c, n) and native(joint['R'], c, n)
                and cost(joint['P']) == joint['P_cost'] == 6244
                and cost(joint['R']) == joint['R_cost'] == 1430)
    check.check('full joint image equality includes the degree-five equation',
                jp == joint['J_P'] and jr == joint['J_R']
                and conv([-source, 1], jr) == jp + [0]
                and value(jr, source) == joint['J_R_at_C'] == -3 * 2**51
                and all(v < 0 for v in jr[:4]) and jr[4] == 0)


def check_elimination(check):
    for r in load('elimination'):
        c, n, source, w = r['c'], r['n'], r['C'], r['witness']
        label = f'elimination source{r["x0"]} n{n}'
        check.check(label + ' unchanged literal source and inputs',
                    source == r['x0'] + 1 and r['N'] == 2 * n - 2
                    and orbit_series(r['x0'], len(c)) == c
                    and all(native(w[k], c, n) for k in ('P', 'Q'))
                    and [cost(w[k]) for k in ('P', 'Q')] == w['input_costs'])
        for k in ('P', 'Q'):
            recon = subtract(multiply([[source], [1]], w['R_' + k]),
                             [[-v for v in conv([-2, 3], w['S_' + k])]])
            check.check(label + ' full root decomposition ' + k,
                        recon == clean(w[k])
                        and value(image(w[k], n - 1), source) == 0)
        raw = subtract(multiply([w['S_P']], w['R_Q']),
                       multiply([w['S_Q']], w['R_P']))
        content = math.gcd(*(v for p in raw for v in p))
        t = [[v // content for v in p] for p in raw]
        check.check(label + ' complete coefficient-content division',
                    content == w['complete_polynomial_content_removed']
                    and clean(t) == clean(w['T']) and cost(t) == w['output_cost'])
        res = residual(t, c, len(c))
        order = next(i for i, v in enumerate(res) if v)
        degree = max(len(trim(p)) - 1 for p in t)
        normal = max(3, max(len(trim(p)) + (j > 0) for j, p in enumerate(t)))
        im = image(t, degree)
        check.check(label + ' full grade, contact and minimally cleared image',
                    order == w['contact_order'] >= r['N']
                    and res[order] == w['first_contact_coefficient']
                    and degree == w['degree_z'] and len(clean(t)) - 1 == w['degree_Y']
                    and normal == w['required_native_n_from_caps']
                    and 2 * normal - 2 == w['required_native_contact']
                    and im == w['original_image'] and value(im, source) == w['original_value']
                    and math.gcd(*im) == w['original_content']
                    and valuation(value(im, source), 2) == w['value_v2'])
        shift = min(i for p in t for i, v in enumerate(p) if v)
        stripped = [p[shift:] for p in t]
        newnormal = max(3, max(len(trim(p)) + (j > 0) for j, p in enumerate(stripped)))
        check.check(label + ' common z removal pays every lost contact row',
                    shift == w['optional_z_factor']
                    and clean(stripped) == clean(w['z_stripped_Q'])
                    and order - shift == w['z_stripped_contact']
                    and newnormal == w['z_stripped_native_n']
                    and 2 * newnormal - 2 == w['z_stripped_normal_contact']
                    and value(image(stripped, degree - shift), source)
                    == w['z_stripped_minimal_clear_value']
                    and w['original_value'] == 2**shift * w['z_stripped_minimal_clear_value'])


def check_cumulative(check):
    r = load('cumulative')
    c, n, source = r['c'], r['n'], r['C']
    q, b, total = r['Q'], [], 1
    for coefficient in c:
        b.append(total)
        total += coefficient
    check.check('cumulative literal identity and original full contact',
                orbit_series(62, len(c)) == c and source == 63 and n == 9
                and native(q, c, n) and cost(q) == r['cost'] == 3
                and all(v > 0 and v & (v - 1) == 0 for v in b)
                and all(b[i] - b[i - 1] == c[i - 1] for i in range(1, len(b))))
    transform = []
    power = [[1]]
    for j in range(5):
        term = multiply([[0] * (4 - j) + q[j]], power)
        transform = subtract(transform, [[-v for v in p] for p in term])
        power = multiply(power, [[-1], [1, -1]])
    check.check('complete integral cumulative transform and paid contact',
                transform == clean(r['B_tuple']) and cost(transform) == r['B_cost'] == 8
                and not any(residual(transform, b, 2 * n + 2))
                and all(len(trim(p)) <= n + 4 - (j > 0) for j, p in enumerate(transform)))
    original = image(q, n - 1)
    transformed = image(r['B_tuple'], n + 3)
    affine = [Fraction(0)] * 5
    for j, coefficient in enumerate(original):
        for k in range(j + 1):
            affine[k] += Fraction(16 * coefficient * math.comb(j, k) * 3**(j - k), 2**j)
    check.check('original images, source values, divisor and odd content retained',
                original == r['J'] == [-576, -1152, -576, 0, 0]
                and transformed == r['B_image'] == affine
                and value(original, source) == r['value'] == -9 * 2**18
                and profile(c, n) == r['mu'] == 18
                and r['B_source'] == 2 * source - 3 == 123
                and value(transformed, r['B_source']) == r['B_value'] == 16 * r['value'])


def check_cycles(check):
    for x0, source, period in ((2, 3, 1), (-10, -9, 2)):
        c, n = orbit_series(x0, 32), 12
        check.check(f'cycle {x0} literal rational series',
                    c == [2**(ell // period) if ell % period == 0 else 0 for ell in range(32)])
        basis = complete_image(c, n, check, f'cycle {x0}')
        check.check(f'cycle {x0} every complete image retains the actual root',
                    len(basis) == 4 and all(value(p, source) == 0 for p in basis))


def check_formal_controls(check):
    for label in ('half', 'critical'):
        a = [0]
        for i in range(1, 65):
            a.append(i * i // 2 if label == 'half'
                     else (3**(i * i) // (2**(i * i) * i)).bit_length() - 1)
        check.check(label + ' literal cumulative exponents',
                    a[1] == 0 and all(a[i] > a[i - 1] for i in range(2, 65)))
        for i in range(2, 64):
            run, following = 2 * i + 1, 2 * i + 3
            gap = a[i + 1] - a[i]
            score = 3 * run - 2 * (i * i + a[i])
            nextscore = 3 * following - 2 * ((i + 1)**2 + a[i + 1])
            threshold = 3 * following - 2 * gap
            check.check(f'{label} i{i} exact decreasing-anchor pd threshold',
                        score > nextscore and 0 < threshold <= 5 * run
                        and (threshold + 4) // 5 >= i // 2)
        partial = Fraction(0)
        for i in range(1, 65):
            ell = i * i
            atom = Fraction((2**a[i] - 2**a[i - 1]) * 2**ell, 3**ell)
            partial += atom
            if label == 'critical':
                b = Fraction(2**(a[i] + ell), 3**ell)
                check.check(f'critical i{i} exact harmonic mass window',
                            Fraction(1, 2 * i) < b <= Fraction(1, i))
            elif i >= 2:
                gap = a[i] - a[i - 1]
                cancel = valuation(2**gap - 1, 3)
                check.check(f'half i{i} fully reduced truncation height denominator',
                            valuation(partial.denominator, 3) == ell - cancel
                            and cancel == 1 + valuation(gap // 2, 3))
        if label == 'half':
            for i in (8, 16, 32):
                qi = Fraction(4, 3) * Fraction(8, 9)**i
                gap = a[i + 1] - a[i]
                ratio = Fraction(2**(gap + 2 * i + 1), 3**(2 * i + 1))
                precision = (i + 1)**2 + a[i]
                finite_tail = sum(Fraction((2**a[j] - 2**a[j - 1]) * 2**(j * j), 3**(j * j))
                                  for j in range(i + 1, 65))
                check.check(f'half i{i} exact next-block precision and tail bounds',
                            valuation(finite_tail.numerator, 2) == precision
                            and finite_tail.denominator % 2 == 1 and ratio <= qi < 1
                            and Fraction(2, 3) * (2**gap - 1) > 2**(i - 1))


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    check = Checker()
    check_source_root(check)
    check_elimination(check)
    check_cumulative(check)
    check_cycles(check)
    check_formal_controls(check)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
