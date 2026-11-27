"""Exact integral quadratic maps, useful finite rows and failed free refunds.

Scope: 119 nonzero prefixes, 357 symbolic rows, 119 determinant identities;
14 product refunds; 708 exhaustive and 400 deterministic further guarded
affine-image lattices; 15 retained native/control cases through J=64. The
last cases verify supplied rows, not their optimality. Complete integer
images are compared with the full quadratic lattice for J<=8.
Expected runtime: under two minutes, single-threaded. No quick mode.
"""
import itertools
import json
import math
import random
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util import quadratic as qd

HERE = Path(__file__).resolve().parent


def need(test, message):
    if not test:
        raise ValueError(message)


def product_refunds():
    cases = json.loads((HERE / 'assets/product_words.json').read_text())
    need([x['J'] for x in cases] == [2, 3, 4, 5, 8, 12, 16], 'entire product domain')
    count = 0
    for case in cases:
        J, word = case['J'], case['word']
        D = J + 1
        A, _ = qd.contact(word, D, 1, J)
        L = qd.kernel(A)
        need(L.nrows() == 2, 'saturated linear contact kernel')
        leads = [sum(int(L[i, j]) * 243 ** j * 128 ** (D - j)
                     for j in range(D + 1)) for i in range(2)]
        g = math.gcd(*leads)
        v = [leads[1] // g, -leads[0] // g]
        P = qd.products(L)
        A2, monos = qd.contact(word, D, 2, 2 * J)
        need(A2 * P.transpose() == fmpz_mat(2 * J, 3), 'product contact')
        S = fmpz_mat(qd.line_coeffs(word, D, 2, monos))
        high = P * S.transpose()
        C = qd.kernel(fmpz_mat([[int(high[i, 2]) for i in range(3)]]))
        ys = qd.native(word)
        values = [sum(int(L[i, j]) * ys[j] for j in range(D + 1)) for i in range(2)]
        constant = v[0] * values[0] + v[1] * values[1]
        need(constant != 0 and constant % 128 ** J == 0, 'constant-factor conductor')
        for coeff in C.tolist():
            aa, bb, cc = map(int, coeff)
            if v[0]:
                d0 = Fraction(aa, v[0])
                d1 = (Fraction(bb) - v[1] * d0) / v[0]
            else:
                d0, d1 = Fraction(bb, v[1]), Fraction(cc, v[1])
            need(d0.denominator == d1.denominator == 1 and
                 v[1] * d1 == cc and v[0] * d0 == aa, 'integral affine product factorization')
            linear = [int(d0) * int(L[0, j]) + int(d1) * int(L[1, j]) for j in range(D + 1)]
            quad = [sum(int(coeff[i]) * int(P[i, j]) for i in range(3)) for j in range(P.ncols())]
            linS = qd.line_coeffs(word, D, 1, [(i,) for i in range(D + 1)])
            lp = [sum(a * b for a, b in zip(linear, row)) for row in linS]
            qp = [sum(a * int(b) for a, b in zip(quad, row)) for row in S.tolist()]
            need(qp == [36 * 128 ** D * constant * a for a in lp] + [0], 'full original factor')
            pl = [a // math.gcd(*lp) for a in lp]
            pq = [a // math.gcd(*qp) for a in qp[:2]]
            need(pq in (pl, [-a for a in pl]), 'extra product contact leaves the same primitive pair')
            count += 1
    return count


def image_indices():
    count = exceptions = 0
    for J in (1, 2, 3):
        for word in itertools.product((0, 1), repeat=3 * J + 1):
            row = qd.inspect(list(word), J)
            if row is not None:
                count += 1
                exceptions += row['extra_image_index'] != 1
    need(count == 708, 'exhaustive guarded image domain')
    rng = random.Random(1124101)
    for J in (4, 5, 6, 8, 12):
        accepted = 0
        while accepted < 80:
            word = [rng.randrange(2) for _ in range(3 * J + 1)]
            row = qd.inspect(word, J)
            if row is not None:
                count += 1
                accepted += 1
                exceptions += row['extra_image_index'] != 1
    witness = qd.inspect([0, 1, 1, 0, 1, 1, 0], 2, keep=True)
    need(witness['hankel_det'] == -2 and witness['extra_image_index'] == 4,
         'free affine saturation fails at the stated word')
    need(witness['image_basis'] == [[128, 11807154548009], [0, 17592186044416]],
         'entire exact affine-image lattice')
    return count, exceptions


def retained_rows(case):
    J, word, source = case['J'], case['word'], case['source']
    D, K = J + 1, 2 * J
    control = case['name'] == 'control'
    p, q, R = (3, 2, 1) if control else (243, 128, 115)
    need(len(word) == D + K and set(word) <= {0, 1}, 'full retained word and binary alphabet')
    ys = [source]
    for bit in word:
        value = p * ys[-1] + R * bit
        need(value % q == 0 and value > 0, 'all ordinary positive endpoints')
        ys.append(value // q)
    need(source == 7 if control else source % 115 == 106, 'unchanged source chart')
    E, monos, _ = qd.reduced_generators(word, D, p, q)
    A = qd.efficient_contacts(word, E, monos, K)
    H = fmpz_mat([[word[i + j] for j in range(J + 1)] for i in range(J + 1)])
    determinant = int(H.det())
    need(determinant != 0 or (control and J == 4), 'all declared Hankel guards; one named outside-guard control')
    need(E.nrows() == 3 * J + 2 and A.rank() == K, 'mixed effective rank')
    toric = fmpz_mat([[A[i, j] for j in range(J)] for i in range(J)])
    need(abs(int(toric.det())) == abs(determinant), 'toric determinant equals Hankel determinant')
    ep = []
    for i in range(D + 1):
        toll = R * sum(word[k] * q ** k * p ** (i - 1 - k) for k in range(i))
        ep.append([q ** (D - i) * toll, q ** (D - i) * p ** i])
    if J <= 8:
        B = qd.kernel(A)
        need(B.nrows() == J + 2, 'mixed integer-kernel rank')
        low = fmpz_mat([qd.lowering(row, monos, word, D, p, q) for row in E.tolist()])
        S = low * fmpz_mat(ep)
        Afull, _ = qd.contact(word, D, 2, K)
        G, _ = qd.generators(D, p, q)
        full = qd.kernel(Afull * G.transpose()) * G
        full_low = fmpz_mat([qd.lowering(row, monos, word, D, p, q) for row in full.tolist()])
        image = qd.image_basis(B, S.transpose())
        need(image == qd.image_basis(full_low, fmpz_mat(ep).transpose()),
             'reduced and full integral source images are equal')
        need(image.nrows() == 2, 'both source coordinates survive')
    useful = zeros = 0
    for supplied in case['prices']:
        row = supplied['row']
        need(len(row) == len(monos), 'every quadratic coefficient retained')
        linear = qd.lowering(row, monos, word, D, p, q)
        need(linear == supplied['linear_row'], 'explicit integral lowering recomputed')
        if not control:
            qd.compress(row, monos, word, D, p, q)
        # Direct formal jets, separate from the effective coefficient matrix.
        jets = qd.efficient_contacts(word, fmpz_mat([row]), monos, K)
        need(not any(int(x[0]) for x in jets.tolist()), 'all formal contact equations')
        raw = sum(row[t] * ys[i] * ys[j] for t, (i, j) in enumerate(monos))
        need(raw == R * sum(linear[i] * ys[i] for i in range(D + 1)) and raw % q ** K == 0,
             'actual source identity and complete conductor')
        b0, a0 = [sum(linear[i] * ep[i][k] for i in range(D + 1)) for k in range(2)]
        need(b0 % R == 0, 'normalized constant is an integer multiple of R')
        pair = [b0, a0] if control else [251 * a0 + 36 * b0, 115 * a0]
        original = source if control else 36 * ((source + 9) // 115) - 5
        g = math.gcd(*pair)
        need(g > 0, 'nonzero polynomial image')
        primitive = [v // g for v in pair]
        value = primitive[0] + primitive[1] * original
        precision = (K + D if control else 7 * (K + D) + 2) - qd.alg.valuation(g)
        need(primitive == supplied['primitive'] and g == supplied['content'] and
             precision == supplied['precision'], 'the entire primitive pair and content are recomputed')
        need(precision <= 0 or value % (1 << precision) == 0, 'primitive binary precision')
        need(bool(value) == supplied['useful_at_source'] and
             abs(value).bit_length() == supplied['value_bits'], 'polynomial nonzero and actual useful are distinguished')
        norm = sum(map(abs, row))
        need(norm == supplied['norm'] and sum(map(abs, linear)) == supplied['linear_norm'], 'exact retained coefficient costs')
        # Integral version of |L(y)| <= (y0+1) r^D ||L||_1.
        need(abs(sum(linear[i] * ys[i] for i in range(D + 1))) * q ** D <=
             (source + 1) * p ** D * sum(map(abs, linear)), 'fully paid endpoint size')
        if not control:
            Sfull = qd.source_matrix(word, D, monos)
            cp = [sum(row[j] * int(Sfull[k, j]) for j in range(len(row))) for k in range(3)]
            need(cp == [R * q ** D * b0, R * q ** D * a0, 0], 'full quadratic source polynomial')
            original_full = [36 * R * q ** D * a for a in pair]
            need(math.gcd(*original_full) == 36 * R * q ** D * g, 'exact full original content factor')
        useful += bool(value)
        zeros += not value
    need(useful > 0, 'at least one retained useful row')
    if control and J in (16, 32, 64):
        need(zeros == 2 and useful == 1, 'two nonzero affine images vanish at the fixed source 7')
    return useful, zeros


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    structural = qd.structural_checks()
    check.check('357 symbolic rows on all 119 prefixes satisfy lowering, compression and determinant identities',
                structural == {'exhaustive_prefixes': 119, 'symbolic_rows': 357, 'toric_determinants': 119})
    check.check('14 affine products refund to their exact remaining linear pair', product_refunds() == 14)
    check.check('1108 guarded affine-image lattices include 42 extra-index examples', image_indices() == (1108, 42))
    cases = json.loads((HERE / 'assets/reduced_rows.json').read_text())
    need([(x['J'], x['name']) for x in cases] ==
         [(j, name) for j in (2, 4, 8, 16, 32, 64) for name in ('random', 'control')] +
         [(j, 'period_defect') for j in (16, 32, 64)], 'entire retained mixed-kernel domain')
    results = [retained_rows(case) for case in cases]
    check.check('15 complete ordinary sources check useful rows and exact primitive prices through J=64',
                len(results) == 15 and all(useful > 0 for useful, _ in results))
    check.check('native Bezout coefficients give the stated uniform lowering constant', 59 * 243 - 112 * 128 == 1)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
