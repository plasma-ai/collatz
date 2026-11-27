"""Check exact Padé content, useful-vector barriers and complete native tests.

Run: uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/pade_flags/evidence/main.py

Domain: ternary image ideals for all cuts at r=1,2,4,6; exact denominator
maxima also at r=8,16,32; 26 cofactor witnesses; three coordinate flags and
the exterior bound at r=4,8,12,16; the rank-30 cut at r=24; full-contact
bases at r=1,2,3,4,5,6,8,12,16; 82 fixed-source twin rows and all cuts at
r=1,2,4; eleven complete finite native/control/twin modules; sixteen
two-state Padé pairs at one unchanged native source. Required inputs are
the assets beside this script and the earlier alternating-gap source.

Arithmetic: integers and fractions, checked unimodular HNF/LLL transforms.
Dependencies: standard library, python-flint, tools.Checker. Expected full
runtime under three minutes. No quick mode. Display logarithms do not decide
checks. The finite checks do not prove an asymptotic useful-price theorem,
actual-H1 acquisition, or independent verification of either claimed proof.
All mathematical obligations remain active under Python -O.
"""

import json
import sys
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, prod
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import contact
import model as a
import two_state


def dot(x, y):
    return sum((u * v for u, v in zip(x, y)), F())


def content_profile(r):
    m, n = 3 * r, 2 * r
    cumulative = 0
    c = []
    for i in range(m + n + 3):
        cumulative += isqrt(i)
        c.append(i * (i - 1) // 2 + cumulative)
    h = [j * (m + n - j) for j in range(n + 1)]
    cols = [h[j] + c[m - j] + 17 * m for j in range(n + 1)]
    H = max(cols)
    for S in range(n + 1):
        tail = a.maximize(m, n, c, h, list(range(m + S, m, -1)))
        augmented = a.maximize(m, n, c, h, list(range(m + S, m - 1, -1)))
        nu = H + tail - augmented - 17 * m
        a.need(nu == H - max(cols[S:]), 'exact denominator optimization formula')
        if r <= 6 and S:
            d = a.data(r)
            basis = a.kernel(d, S)
            image = gcd(*(int(dot(b, d['ell'])) for b in basis))
            a.need(a.vp(image, 3) == nu < d['G'], 'actual saturated kernel image ideal')
            if S == n:
                Ar = int(dot(basis[0], d['Acols']))
                Br = int(dot(basis[0], d['ell']))
                common = gcd(Ar, Br)
                a.need(
                    common and Ar // common % 3 == 0 and Br // common % 3 != 0,
                    'full exact Padé line has an integer nonroot guard',
                )
        if (r, S) == (4, 8):
            a.need(nu == 1, 'not every Padé cut contains a ternary unit')


def unit_witnesses():
    records = json.loads((HERE / 'assets/unit_vectors.json').read_text())
    a.need(len(records) == 26, 'complete declared cofactor domain')
    for rec in records:
        d = a.data(rec['r'])
        result = a.cofactor(d, rec['S'], rec['t'])
        a.need(
            all(result[key] == rec[key] for key in rec),
            'primitive cofactor and binary multiplier',
        )
        vec = list(map(int, rec['coeffs']))
        a.need(int(dot(vec, d['ell'])) % 3 != 0, 'explicit ternary-unit image')
        a.need(
            all(dot(vec, t) == 0 for t in a.tails(d, rec['S'])),
            'all exact tail equations',
        )
        if (rec['r'], rec['S']) in ((8, 7), (16, 13)):
            a.need(
                a.weight(d, vec) > F(2 ** d['E'], 3 ** (d['H'] + 16)),
                'this cofactor construction exceeds the useful threshold',
            )


def coordinate_basis(d, basis, order):
    matrix = fmpz_mat([[row[j] for j in order] for row in basis]).hnf()
    rows = [
        [int(matrix[i, j]) for j in range(matrix.ncols())]
        for i in range(matrix.nrows())
    ]
    pivots = [next(j for j, x in enumerate(row) if x) for row in rows]
    for i in range(len(rows) - 1, -1, -1):
        for t in range(i + 1, len(rows)):
            p = pivots[t]
            multiplier = (2 * rows[i][p] + rows[t][p]) // (2 * rows[t][p])
            rows[i] = [x - multiplier * y for x, y in zip(rows[i], rows[t])]
    a.need(
        fmpz_mat(rows).hnf() == matrix,
        'coordinate flag preserves the whole row lattice',
    )
    W = [sum((abs(x) * d['w'][j] for x, j in zip(row, order)), F()) for row in rows]
    diagonals = [abs(row[p]) * d['w'][order[p]] for row, p in zip(rows, pivots)]
    return max(W), diagonals


def price_repairs(r, S):
    d = a.data(r)
    basis = a.kernel(d, S)
    k = len(basis)
    threshold = F(2 ** d['E'], 3 ** (d['H'] + 16))
    standard = list(range(d['n'] + 1))
    zigzag = []
    lo, hi = 0, d['n']
    while lo <= hi:
        zigzag.append(lo)
        lo += 1
        if lo <= hi:
            zigzag.append(hi)
            hi -= 1
    prices = []
    for order in (standard, standard[::-1], zigzag):
        maximum, diagonal = coordinate_basis(d, basis, order)
        a.need(
            maximum > threshold,
            'tested coordinate flag does not pay even the unadjusted threshold',
        )
        prices.append(a.lg(maximum))
    _, diagonal = coordinate_basis(d, basis, standard)
    denominator = lcm(*(w.denominator for w in d['w']))
    weighted = fmpz_mat(
        [[int(x * w * denominator) for x, w in zip(row, d['w'])] for row in basis]
    )
    gram = int((weighted * weighted.transpose()).det())
    covol_squared = F(gram, denominator ** (2 * k))
    bound_squared = (
        covol_squared * max(diagonal) ** 2 * k**k * (d['n'] + 1) / prod(diagonal) ** 2
    )
    a.need(
        bound_squared > threshold**2, 'exterior lower bound is insufficient at this cut'
    )
    print(
        f'price repairs r={r}, S={S}: flags={prices}; exterior={a.lg(bound_squared) / 2:.6f}',
        flush=True,
    )


def larger_cut():
    d = a.data(24)
    basis = a.kernel(d, 19)
    reduced = a.reduce(d, basis)
    a.need(len(reduced) == 30, 'rank-30 exact saturated cut')
    units = [row for row in reduced if int(dot(row, d['ell'])) % 3]
    a.need(
        units and min(a.weight(d, row) for row in units) < F(2) ** (-174),
        'finite large-cut unit witness, every coefficient retained',
    )
    a.need(
        max(a.weight(d, row) for row in reduced) <= 2,
        'entire finite reduced basis has bounded weight',
    )
    print(
        'r=24 S=19 minimum unit log weight',
        min(a.lg(a.weight(d, row)) for row in units),
        flush=True,
    )


def full_contact(r):
    d = a.data(r)
    rho, rows, anchors = nonlinear_source()
    power, carry, clock = a.compose(3, rows[: d['L']])
    series = F(3**16 * carry, 3**power)
    for exponent in (0, d['G'] - 1, d['G']):
        basis = a.lattice_e(d, exponent)
        reduced = a.reduce(d, basis)
        a.need(len(reduced) == d['n'] + 1, 'full-rank homogeneous basis')
        for row in reduced:
            for _, bits, coeff in d['obligations']:
                a.need(
                    int(dot(row, coeff)) % 2**bits == 0,
                    'every original binary obligation',
                )
            a.need(int(dot(row, d['ell'])) % 3**exponent == 0, 'full ternary contact')
            Ar, Br = int(dot(row, d['Acols'])), int(dot(row, d['ell']))
            common = gcd(Ar, Br)
            if common:
                A, B = Ar // common, Br // common
                Q = F(Ar, 3 ** (d['H'] + 16))
                P = F(Br, 3 ** d['H'])
                endpoint = (
                    F(3 ** d['H'], common)
                    * Q
                    * F(3**16, 3**power)
                    * 2**clock
                    * anchors[d['L']][2]
                )
                residual = F(3 ** d['H'], common) * (Q * series - P)
                value = A * rho + B
                precision = d['E'] - a.vp(common, 2)
                a.need(
                    value == endpoint - residual,
                    'same nonlinear source and complete endpoint',
                )
                a.need(
                    a.vp(endpoint, 2) >= precision and a.vp(residual, 2) >= precision,
                    'both original residuals after every primitive refund',
                )
                if A * B > 0 or (A == 0) != (B == 0):
                    a.need(value != 0, 'positive-source sign guard')
                tail_index = d['m'] - d['n'] + 1
                z = F(2**18, 3**17)
                tail = F(2, 3) ** d['c'][tail_index] * z**tail_index / (1 - z)
                if abs(Q) > a.weight(d, row) * tail:
                    a.need(
                        Q * P > 0 and 0 < P / Q < 3,
                        'exact sufficient real guard excludes every integer root',
                    )
                if value:
                    a.need(
                        F(2) ** precision <= max(abs(A), abs(B)) * (rho + 1),
                        'ordinary nonzero integer size',
                    )
            if exponent == d['G']:
                a.need(
                    a.weight(d, row) < F(2 ** d['E'], 3 ** (d['H'] + 16 - d['G'])),
                    'finite full-contact basis has a positive paid margin',
                )
            # A rational coefficient divisible by 2^E vanishes if its cleared
            # ordinary absolute value is smaller. This is an exact comparison.
            W = a.weight(d, row)
            for s, t in enumerate(a.tails(d, d['n']), start=1):
                k = d['m'] + s
                Hk = max(d['h'][j] + d['c'][k - j] for j in range(d['n'] + 1)) + 17 * k
                i = k - d['n']
                gi = F(2 ** (d['c'][i] + 18 * i), 3 ** (d['c'][i] + 17 * i))
                if W * gi * 3**Hk < 2 ** d['E']:
                    a.need(dot(row, t) == 0, 'forced exact Padé collapse')


@lru_cache(maxsize=1)
def nonlinear_source():
    depths = [16 + i + isqrt(i) for i in range(83)]
    rows = [(depths[i], 1, depths[i + 1] + 1) for i in range(82)]
    rho, anchors = a.source(rows, depths)
    a.need(
        rho.bit_length() == 5260,
        'one unchanged nonlinear source for every tested order',
    )
    return rho, rows, anchors


def twin_prefix():
    rec = json.loads((HERE / 'assets/profile_twin.json').read_text())
    rows, banks, c = a.twin(82)
    a.need(
        rec['source'] == 7
        and rec['rows'] == [list(row) for row in rows]
        and rec['banks'] == [str(x) for x in banks],
        'one fixed source for all 82 prefixes',
    )
    a.need(
        rows[:4]
        == [(16, 138553, 19), (18, 44297, 20), (19, 1910075, 21), (20, 8650631, 23)],
        'explicit infinite-construction initial values',
    )
    a.need(
        rows[2][1] ** 5 > 3 ** (3 * rows[2][2]) and rows[0][1] != 1,
        'positive-clearance and native-carry hypotheses fail explicitly',
    )
    return rows, banks, c


def twin_flags(r):
    d = dict(a.data(r))
    m, n, E, H = (d[k] for k in ('m', 'n', 'E', 'H'))
    rows, _, c = a.twin(m + 2 * n + 3)
    f = [carry * F(2, 3) ** c[i] for i, (_, carry, _) in enumerate(rows)]
    scales = [F(2 ** (m * j), 3 ** d['h'][j]) for j in range(n + 1)]
    B = a.identity(n + 1)
    for s in range(1, n + 1):
        vals = [scales[j] * f[m + s - j] for j in range(n + 1)]
        v = min(a.vp(x, 2) for x in vals)
        bits = E - 18 * (m + s) - v
        if bits <= 0:
            continue
        normalized = [x / F(2) ** v for x in vals]
        denominator = lcm(*(x.denominator for x in normalized))
        a.need(denominator % 2 == 1, 'binary normalization uses only odd denominators')
        B = a.congruence(B, [int(x * denominator) for x in normalized], 2, bits)
    z = F(2**18, 3**17)
    Pcols = [
        d['w'][j] * sum((f[i] * z**i for i in range(m - j + 1)), F())
        for j in range(n + 1)
    ]
    ell = [int(3**H * x) for x in Pcols]
    a.need(all(3**H * x == y for x, y in zip(Pcols, ell)), 'full twin denominators')
    d.update(
        rows=[[int(B[i, j]) for j in range(n + 1)] for i in range(n + 1)], f=f, ell=ell
    )
    for S in range(n + 1):
        basis = a.kernel(d, S) if S else d['rows']
        nu = a.vp(gcd(*(int(dot(row, ell)) for row in basis)), 3)
        predicted = H - max(d['h'][j] + c[m - j] + 17 * m for j in range(S, n + 1))
        a.need(
            nu == predicted < d['G'],
            'same exact ternary content, potentially different lattice shape',
        )
        reduced = a.reduce(d, basis)
        threshold = F(2**E, 8 * 3 ** (H + 16 - nu))
        cheap = 0
        for row in reduced:
            Ar = int(dot(row, d['Acols']))
            Br = int(dot(row, ell))
            a.need(
                Ar % 3**nu == 0 and Br % 3**nu == 0,
                'known ternary content divides both columns',
            )
            value = (7 * Ar + Br) // 3**nu
            W = a.weight(d, row)
            a.need(value % 2**E == 0, 'original fixed-source precision')
            if W < threshold:
                cheap += 1
                a.need(
                    value == 0, 'every tested below-threshold vector is a source zero'
                )
            elif value:
                a.need(
                    F(2**E) <= 8 * 3 ** (H + 16 - nu) * W,
                    'exact ordinary-size lower bound',
                )
        a.need(
            max(a.weight(d, row) for row in reduced) >= threshold,
            'last minimum is not inferred from small directions',
        )
        if (r, S) == (4, 3):
            a.need(
                cheap == 5 and len(reduced) == 6,
                'five cheap source-zero directions at rank six',
            )


def native_source():
    depths = [16 + i for i in range(43)]
    rows = [
        (
            depths[i],
            2 ** (3 if i % 2 == 0 else 1) - 1,
            depths[i + 1] + (3 if i % 2 == 0 else 1),
        )
        for i in range(42)
    ]
    rho, anchors = a.source(rows, depths)
    prior = json.loads(
        (
            HERE.parents[1] / 'native_profiles/evidence/assets/alternating_gaps.json'
        ).read_text()
    )
    a.need(
        str(rho) == prior['source'] and rho.bit_length() == 1660,
        'same retained native original source',
    )
    return rho, rows, anchors


def contact_modules():
    records = json.loads((HERE / 'assets/contact_vectors.json').read_text())
    expected = ['seed21819'] + [f'grouped_alternating_{r}' for r in (1, 2, 4)]
    expected += ['cycle_3_-1_17', 'cycle_5_1_13', 'cycle_5_1_17']
    expected += [f'nonnative_profile_twin_{r}' for r in (1, 2, 4, 8)]
    a.need(
        [rec['label'] for rec in records] == expected, 'all declared complete modules'
    )
    rho, rows, anchors = native_source()
    epochs = [a.compose(3, rows[2 * i : 2 * i + 2]) for i in range(21)]
    for i, (D, A, k) in enumerate(epochs):
        a.need(
            (D, k) == (33 + 4 * i, 39 + 4 * i) and A == 7 * 3**17 * 9**i + 2**20 * 4**i,
            'complete grouped native carries',
        )
    q = F(2, 3)
    ff = [(7 * 3**17 * 9**i + 2**20 * 4**i) * q ** (2 * i * (i - 1)) for i in range(21)]
    a.need(
        all(
            ff[i + 2]
            == 13 * q ** (4 * i + 4) * ff[i + 1] - 36 * q ** (8 * i + 4) * ff[i]
            for i in range(19)
        ),
        'exact two-state functional recurrence',
    )
    twinrows, twinbanks, _ = twin_prefix()
    for rec in records:
        label = rec['label']
        m, n = rec['m'], rec['n']
        if label == 'seed21819':
            aa, rr = a.actual(3, 1, 21819, row_limit=2)
            result = contact.test(
                rec, 5455, rr, [x[2] for x in aa], 2, F(2, 3), [F(1), F(1)]
            )
            a.need(
                result['f1'] == '84' and result['raw_head'] == 256,
                'native unit-head transfer fails',
            )
        elif label.startswith('grouped'):
            contact.test(
                rec,
                rho,
                epochs,
                [anchors[2 * i][2] for i in range(22)],
                33,
                F(2**39, 3**37),
                [F(2 ** (4 * m * j), 3 ** (4 * j * (m + n - j))) for j in range(n + 1)],
            )
        elif label.startswith('cycle'):
            _, qs, signs, seeds = label.split('_')
            multiplier, sign, seed = int(qs), int(signs), int(seeds)
            aa, period = a.actual(multiplier, sign, seed, row_limit=30)
            a.need(aa[-1][3] == seed, 'control cycle closes')
            rr = (period * 4)[:4]
            banks = [aa[0][2]]
            for D, A, k in rr:
                value = multiplier**D * banks[-1] + A
                a.need(value % 2**k == 0, 'complete control endpoint')
                banks.append(value // 2**k)
            if multiplier == 5:
                a.need(
                    all((2 ** x[1] * x[2] - 1) % 3 == 0 for x in aa),
                    'literal multiplier-five chart',
                )
            contact.test(
                rec, aa[0][2], rr, banks, aa[0][1], F(2, multiplier), [F(1), F(1)]
            )
        else:
            contact.test(
                rec,
                7,
                twinrows,
                twinbanks,
                16,
                F(2**18, 3**17),
                [F(2 ** (m * j), 3 ** (j * (m + n - j))) for j in range(n + 1)],
            )


def two_state_pairs():
    fixed = native_source()
    records = json.loads((HERE / 'assets/two_state_vectors.json').read_text())
    expected = [('joint_even', 3 * r + 1, r) for r in range(1, 9)]
    expected += [('combined_pade', 3 * r, 2 * r) for r in range(1, 9)]
    a.need(
        [(rec['kind'], rec['m'], rec['n']) for rec in records] == expected,
        'sixteen specified native pairs',
    )
    for rec in records:
        m, n = rec['m'], rec['n']
        result = (
            two_state.joint(m, n, fixed)
            if rec['kind'] == 'joint_even'
            else two_state.adaptive(m, n, fixed)
        )
        a.need(
            all(result[key] == rec[key] for key in rec),
            'reconstruct every exact native coefficient and primitive pair',
        )
        A, B = int(rec['A']), int(rec['B'])
        a.need(A % 3 == 0 and B % 3 != 0, 'native all-integer nonroot guard')
        if rec['kind'] == 'joint_even':
            a.need(
                max(abs(A), abs(B)) > 2 ** rec['precision'],
                'full joint-filter test has negative paid gain',
            )
            Q, P = F(result['Q']), F(result['P'])
            H = result['H']
            a.need(
                lcm((3**16 * Q).denominator, P.denominator) == 3**H,
                'joint filter exact full denominator',
            )
            a.need(
                a.vp(P, 3) == -H and a.vp(Q, 3) == -(2 * m * n - n * n + 32 * n),
                'joint filter unique ternary extremal terms',
            )
            a.need(
                max(abs(A), abs(B)) == 3 ** (H + 16) * Q / int(rec['content']),
                'dominant source column and complete gcd give the exact primitive price',
            )
        elif m >= 9:
            a.need(
                max(abs(A), abs(B)) > 2 ** rec['precision'],
                'tested combined-series outside cost exceeds precision',
            )
            coeff = list(map(F, rec['coefficients']))
            a.need(
                all(a.vp(coeff[j], 3) == -j * (m + n - j) for j in range(n + 1)),
                'exact combined-series cofactor ternary valuations',
            )
        if rec['kind'] == 'combined_pade':
            H = (m * (m - 1) + n * (n + 1)) // 2 + 17 * m
            a.need(
                a.vp(F(result['P']), 3) == -H
                and a.vp(3**16 * F(result['Q']), 3) == 16 - n * (m + 17),
                'combined-series all-order guard formulas at the retained orders',
            )
        print(
            f'two-state {rec["kind"]} m={m} n={n}: paid gain={result["paid_gain"]:.6f}',
            flush=True,
        )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker()

    def check(name, function):
        try:
            function()
        except Exception as error:
            checker.check(name, False, repr(error))
        else:
            checker.check(name, True)

    for r in (1, 2, 4, 6, 8, 16, 32):
        check(f'exact ternary image profile r={r}', lambda r=r: content_profile(r))
    check('26 complete cofactor unit witnesses', unit_witnesses)
    for r, S in ((4, 3), (8, 7), (12, 10), (16, 13)):
        check(
            f'coordinate and exterior price repairs r={r}',
            lambda r=r, S=S: price_repairs(r, S),
        )
    for r in (1, 2, 3, 4, 5, 6, 8, 12, 16):
        check(
            f'whole homogeneous lattices and forced collapse r={r}',
            lambda r=r: full_contact(r),
        )
    check('larger rank-30 exact cut', larger_cut)
    check('fixed-source twin recurrence and failed native hypotheses', twin_prefix)
    for r in (1, 2, 4):
        check(
            f'twin content and source-zero short directions r={r}',
            lambda r=r: twin_flags(r),
        )
    check('eleven complete finite original-source modules', contact_modules)
    check('sixteen complete native two-state Padé pairs', two_state_pairs)
    check(
        'negative-toll, multiplier-five chart and source-zero controls',
        a.control_charts,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
