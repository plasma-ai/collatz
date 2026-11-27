"""Exact finite evidence for L11702, L11703 and their planar source forms.

Replay six selected bounded-basis pairs at r=1,2,4,8,16,24 on one positive
source realizing 162 complete native rows. Check coefficient congruences,
triangular costs, the complete planar lattice, nearest-plane certificates,
the specified phase, both original residuals and whole primitive content.
Replay four deliberately skew pairs, four homogeneous useful-vector guards
at one separate fixed source, and all native controls. Finite checks do not
prove cofinal pair selection or an actual-H1 supplier.

Run from the repository root with uv run --no-sync python <this file>.
Dependencies: Python standard library and tools.Checker. Expected runtime:
under one minute. No cached verdict or lattice-reduction package is used.
"""

import importlib.util
import json
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
EXACT = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/util/exact.py'
SPEC = importlib.util.spec_from_file_location('complete_source_exact', EXACT)
e = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e)


def ceiling_log(value):
    value = F(value)
    result = value.numerator.bit_length() - value.denominator.bit_length()
    while F(2) ** result < value:
        result += 1
    while F(2) ** (result - 1) >= value:
        result -= 1
    return result


def configuration(r):
    m, n = 3 * r, 2 * r
    length = m + n + 1
    precision = m * (m + 1) // 2 + m * n + 18 * length
    c, total = [], 0
    for i in range(length + n + 3):
        total += isqrt(i)
        c.append(i * (i - 1) // 2 + total)
    h = [j * (m + n - j) for j in range(n + 1)]
    weights = [F(2 ** ((m + 18) * j), 3 ** (h[j] + 17 * j))
               for j in range(n + 1)]
    beta = [max(0, precision - 18 * (m + n - j + 1) - m * j
                - (n - j) * (c[m - j + 1] - c[m - j]) - c[m - j + 1])
            for j in range(1, n + 1)]
    radius = 2 ** beta[-1] * weights[-1]
    H = max(h[j] + c[m - j] + 17 * m for j in range(n + 1))
    G = H - (n * (m + 17) - 16)
    prefix, value = [], F()
    for i in range(m + 1):
        value += F(2 ** (c[i] + 18 * i), 3 ** (c[i] + 17 * i))
        prefix.append(value)
    pcols = [weights[j] * prefix[m - j] for j in range(n + 1)]
    ell = [int(3**H * x) for x in pcols]
    acols = [int(3 ** (H + 16) * x) for x in weights]
    e.need(all(3**H * x == y for x, y in zip(pcols, ell)), 'whole P denominator')
    e.need(all(3 ** (H + 16) * x == y for x, y in zip(weights, acols)), 'whole Q denominator')
    obligations = []
    for k in range(m + 1, length):
        values = [m * j + c[k - j] for j in range(n + 1)]
        minimum = min(values)
        bits = precision - 18 * k - minimum
        if bits <= 0:
            continue
        modulus = 2**bits
        row = [0 if values[j] - minimum >= bits else
               2 ** (values[j] - minimum) * pow(3, -h[j] - c[k - j], modulus) % modulus
               for j in range(n + 1)]
        obligations.append((bits, row))
    e.need(min(m * j + c[length - j] + 18 * length for j in range(n + 1)) >= precision,
           'all subsequent rows automatic by increasing c')
    return dict(r=r, m=m, n=n, length=length, E=precision, c=c, h=h,
                w=weights, beta=beta, R=radius, H=H, G=G,
                ell=ell, acols=acols, obligations=obligations)


def norm(vector, data):
    return sum((abs(a) * b for a, b in zip(vector, data['w'])), F())


def functional(vector, columns):
    return sum(a * b for a, b in zip(vector, columns))


def modular(vector, data, head):
    e.need(len(vector) == data['n'] + 1 and vector[0] == head, 'whole coefficient vector and head')
    for bits, row in data['obligations']:
        e.need(functional(vector, row) % 2**bits == 0, 'every original coefficient congruence')


def triangular(vector, data, index):
    e.need(all(x == 0 for x in vector[:index]), 'triangular support')
    if index:
        e.need(vector[index] == 2 ** data['beta'][index - 1], 'proved exact diagonal')
    else:
        e.need(vector[0] == 1, 'unit head')
    for j in range(index + 1, data['n'] + 1):
        diagonal = 2 ** data['beta'][j - 1]
        e.need(-diagonal <= 2 * vector[j] < diagonal, 'canonical size-reduced tail coordinate')


def plane_check(record, data, directions):
    U, V = [norm(vector, data) for vector in directions]
    a, b = [functional(vector, data['ell']) for vector in directions]
    e.need(a % 3 != 0, 'unit planar coefficient')
    modulus = 3 ** data['G']
    plane = record['plane_basis']
    e.need(abs(plane[0][0] * plane[1][1] - plane[0][1] * plane[1][0]) == modulus,
           'whole planar congruence lattice by exact index')
    e.need(all((a * x + b * y) % modulus == 0 for x, y in plane), 'two complete homogeneous directions')
    exps = [ceiling_log(U), ceiling_log(V)]
    shift = -min(exps)
    u, v = [2 ** (x + shift) for x in exps]
    weighted = [[x * u, y * v] for x, y in plane]

    def dot(x, y):
        return sum(a * b for a, b in zip(x, y))

    N = dot(weighted[0], weighted[0])
    second = dot(weighted[1], weighted[1])
    cross = dot(weighted[0], weighted[1])
    determinant = modulus * u * v
    e.need(N <= second and 2 * abs(cross) <= N, 'exact planar Gauss reduction')
    e.need(4 * N >= determinant, 'dyadic shape loss at most one bit')
    # The actual weights lie within a factor two of these dyadic weights,
    # so the actual shape loss is at most two bits.
    delta = 3 ** (data['G'] - 1) - functional(record['head_base'], data['ell'])
    x, y = record['correction']
    e.need((a * x + b * y - delta) % modulus == 0, 'specified affine target')
    cover_squared = (F(N, 2) + F(determinant**2, 2 * N)) / F(2) ** (2 * shift)
    e.need((abs(x) * U + abs(y) * V) ** 2 <= cover_squared, 'exact correction covering price')
    return cover_squared


def source_form(record, data, fixed):
    vector = [int(x) for x in record['coefficients']]
    modular(vector, data, 1)
    Ar = functional(vector, data['acols'])
    Br = functional(vector, data['ell'])
    e.need(Br % 3 ** data['G'] == 3 ** (data['G'] - 1), 'exact original ternary contact')
    common = gcd(Ar, Br)
    A, B = Ar // common, Br // common
    e.need(common % 2 == 1 and A % 3 == 0 and B % 3 != 0, 'primitive integer nonroot guard')
    e.need(gcd(A, B) == 1 and [str(A), str(B), str(common)] ==
           [record['A'], record['B'], record['content']], 'entire retained primitive content')
    rho, rows, anchors = fixed
    Ptotal, C, K = e.compose(3, rows[:data['length']])
    Q, P = F(Ar, 3 ** (data['H'] + 16)), F(Br, 3 ** data['H'])
    endpoint = F(3 ** data['H'], common) * Q * F(3**16, 3**Ptotal) * 2**K * anchors[data['length']][2]
    residual = F(3 ** data['H'], common) * (Q * 3**16 * F(C, 3**Ptotal) - P)
    e.need(A * rho + B == endpoint - residual and A * rho + B != 0, 'one unchanged ordinary source')
    e.need((not endpoint or e.vf(endpoint) >= data['E']) and
           (not residual or e.vf(residual) >= data['E']), 'both original residual precisions')
    height = max(abs(A), abs(B))
    W = norm(vector, data)
    e.need(height <= 3 ** (data['n'] * (data['m'] + 17) + 1) * W, 'full forced refund price')
    e.need(height <= 2 ** (data['E'] - record['gain_lower']), 'stated integer gain lower bound')


def phase_case(record, fixed):
    data = configuration(record['r'])
    e.need((data['E'], data['G']) == (record['E'], record['G']), 'declared precision and contact')
    directions = record['directions']
    e.need(len(set(record['indices'])) == 2, 'distinct triangular directions')
    e.need([str(functional(vector, data['ell'])) for vector in directions] == record['direction_ell'],
           'retained exact ternary images')
    for vector, index in zip(directions, record['indices']):
        modular(vector, data, 0)
        triangular(vector, data, index)
        e.need(norm(vector, data) <= F(data['n'] + 1, 2) * data['R'], 'paid direction')
    base = record['head_base']
    modular(base, data, 1)
    triangular(base, data, 0)
    e.need(norm(base, data) <= 1 + F(data['n'], 2) * data['R'], 'paid head-one base')
    x, y = record['correction']
    vector = [a + x * b + y * c for a, b, c in zip(base, *directions)]
    e.need(vector == list(map(int, record['coefficients'])), 'actual chosen coefficient form')
    plane_check(record, data, directions)
    source_form(record, data, fixed)


def skew_case(record):
    data = configuration(record['r'])
    left, right = record['pair']
    neutral = record['neutral']
    for vector in (left, right, neutral):
        modular(vector, data, 0)
    e.need([b - a for a, b in zip(left, right)] == neutral, 'retained neutral difference')
    e.need(any(left[i] * right[j] != left[j] * right[i]
               for i in range(data['n'] + 1) for j in range(i)), 'independent binary directions')
    modulus = 3 ** data['G']
    a, b = [functional(vector, data['ell']) for vector in (left, right)]
    e.need(a % 3 != 0 and (a - b) % modulus == 0, 'equal unit ternary images')
    U, V = norm(left, data), norm(right, data)
    e.need(max(U, V) <= 10 * (data['n'] + 1) * data['R'], 'whole pair price')
    e.need(max(U, V) <= 7 * min(U, V), 'comparable actual norms')
    e.need(U * U + V * V < 8 * U * V, 'short (1,-1) forces quadratic shape loss')
    # This is an exact lower bound for the diagonal l1 correction price.
    delta = (3 ** (data['G'] - 1) - functional(record['head_base'], data['ell'])) * pow(a, -1, modulus) % modulus
    distance = min(delta, modulus - delta)
    e.need(distance > 0, 'nontrivial retained affine phase')
    return distance * min(U, V)


def cutoff_cases(fixed):
    assets = EXACT.parent.parent / 'assets/unguarded_short_vectors.json'
    records = json.loads(assets.read_text())
    e.need([x['r'] for x in records] == [4, 8, 16], 'retained cutoff inputs')
    rho, rows, anchors = fixed
    for record, expected_shift in zip(records, [4, 7, 13]):
        data = configuration(record['r'])
        q = [F(x) for x in record['q']]
        coefficients = [x * 3 ** data['h'][j] / 2 ** (data['m'] * j)
                        for j, x in enumerate(q)]
        e.need(all(x.denominator == 1 for x in coefficients), 'cutoff keeps every module coordinate')
        integral = [int(x) for x in coefficients]
        modular(integral, data, integral[0])
        z = F(2**18, 3**17)
        Q = sum((x * z**j for j, x in enumerate(q)), F())
        Ptotal, C, K = e.compose(3, rows[:data['length']])
        prefix, value = [], F()
        for i in range(data['length']):
            value += F(2 ** (data['c'][i] + 18 * i), 3 ** (data['c'][i] + 17 * i))
            prefix.append(value)
        first_guard = None
        first_P = None
        for shift in range(data['n'] + 1):
            M = data['m'] + shift
            P = sum((x * z**j * prefix[M - j] for j, x in enumerate(q)), F())
            scale = lcm((3**16 * Q).denominator, P.denominator)
            Ar, Br = int(scale * 3**16 * Q), int(scale * P)
            common = gcd(Ar, Br)
            A, B = Ar // common, Br // common
            precision = data['E'] - e.v2(common)
            endpoint = F(scale, common) * Q * F(3**16, 3**Ptotal) * 2**K * anchors[data['length']][2]
            residual = F(scale, common) * (Q * 3**16 * F(C, 3**Ptotal) - P)
            e.need(A * rho + B == endpoint - residual, 'cutoff keeps the original source')
            e.need((not endpoint or e.vf(endpoint) >= precision) and
                   (not residual or e.vf(residual) >= precision), 'cutoff pays both residuals')
            if shift == 0:
                first_P = P
                e.need([str(A), str(B)] == [record['A'], record['B']], 'initial primitive witness')
            if A % 3 == 0 and B % 3 != 0:
                first_guard = shift
                e.need(max(abs(A), abs(B)) > F(2) ** precision, 'first repaired guard loses the entire positive margin')
                break
            e.need(P == first_P, 'preceding added numerator coefficients vanish exactly')
        e.need(first_guard == expected_shift, 'exact first successful cutoff')


def homogeneous_guard(record, fixed):
    data = configuration(record['r'])
    vector = list(map(int, record['coefficients']))
    modular(vector, data, 0)
    Ar = functional(vector, data['acols'])
    Br = functional(vector, data['ell'])
    e.need(Br % 3 != 0, 'useful homogeneous vector has a ternary-unit image')
    common = gcd(Ar, Br)
    A, B = Ar // common, Br // common
    refund = e.v2(common)
    e.need([str(A), str(B), str(common)] == [record['A'], record['B'], record['content']],
           'whole homogeneous primitive content')
    e.need(common % 3 != 0 and A % 3 == 0 and B % 3 != 0, 'nonroot guard without forced ternary refund')
    e.need(refund == record['binary_refund'], 'full binary content paid')
    W = norm(vector, data)
    full_height = 3 ** (data['H'] + 16) * W
    e.need(full_height <= F(2) ** (data['E'] - record['full_price_gain_lower']),
           'finite homogeneous full-denominator price')
    height = max(abs(A), abs(B))
    e.need(height <= full_height / 2**refund, 'complete homogeneous height bound')
    e.need(height <= F(2) ** (data['E'] - refund - record['gain_lower']),
           'finite primitive homogeneous gain')
    rho, rows, anchors = fixed
    Ptotal, carry, clock = e.compose(3, rows[:data['length']])
    Q = F(Ar, 3 ** (data['H'] + 16))
    P = F(Br, 3 ** data['H'])
    endpoint = F(3 ** data['H'], common) * Q * F(3**16, 3**Ptotal) * 2**clock * anchors[data['length']][2]
    residual = F(3 ** data['H'], common) * (Q * 3**16 * F(carry, 3**Ptotal) - P)
    value = A * rho + B
    e.need(value == endpoint - residual and value != 0, 'unchanged homogeneous original source')
    e.need((not endpoint or e.vf(endpoint) >= data['E'] - refund) and
           (not residual or e.vf(residual) >= data['E'] - refund), 'both homogeneous residuals')
    e.need(e.v2(value) >= data['E'] - refund and rho.bit_length() == record['source_bits'] == 5260,
           'complete precision at the declared homogeneous source')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    phases = json.loads((HERE / 'assets/phase_pairs.json').read_text())
    skew = json.loads((HERE / 'assets/skew_pairs.json').read_text())
    guards = json.loads((HERE / 'assets/homogeneous_guards.json').read_text())
    e.need([x['r'] for x in phases['orders']] == [1, 2, 4, 8, 16, 24], 'full phase range')
    e.need([x['r'] for x in skew] == [2, 4, 8, 16], 'full skew range')
    e.need([x['r'] for x in guards] == [4, 8, 12, 16], 'full homogeneous guard range')
    e.need(phases['source_rows'] == 162, 'unchanged full source fixture')
    depths = [16 + i + isqrt(i) for i in range(163)]
    rows = [(depths[i], 1, depths[i + 1] + 1) for i in range(162)]
    rho, anchors = e.source(rows, depths)
    e.need(rho.bit_length() == 17264, 'one declared positive source')
    fixed = rho, rows, anchors
    checker = Checker()

    def check(name, function):
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)

    for record in phases['orders']:
        check(f'complete bounded-basis phase r={record["r"]}', lambda rec=record: phase_case(rec, fixed))
    for record in skew:
        check(f'comparable short skew pair r={record["r"]}', lambda rec=record: skew_case(rec))
    guard_rho, guard_anchors = e.source(rows[:82], depths[:83])
    guard_fixed = guard_rho, rows[:82], guard_anchors
    for record in guards:
        check(f'fully paid homogeneous guard r={record["r"]}',
              lambda rec=record: homogeneous_guard(rec, guard_fixed))
    check('negative-toll, quinary-chart and source-zero controls', e.control_charts)
    check('numerator-cutoff repair pays its losing denominator', lambda: cutoff_cases(fixed))

    def seed_control():
        anchors, rows = e.actual(3, 1, 21819, row_limit=2)
        e.need(rows == [(2, 1, 3), (2, 63, 11)], 'complete non-unit shallow carry')
        e.need(e.compose(3, rows)[1] == 513 and anchors[0][2] == 5455, 'original source and carry')

    check('complete seed21819 carry control', seed_control)
    checker.check('strict comparison signs', 3**5 < 2**8 and 3**25 > 2**36 and 3**7 < 2**12)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
