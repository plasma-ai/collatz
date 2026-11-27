"""Exact rational-prefix gap and its original-bank repeated-block repair."""
from local_checks import require
from selector_test import *
import prefix_blocks as PB
from flint import fmpz_poly as Poly

def poly_monomial(a, k):
    return Poly([0] * k + [a])

def test(prefix, d, R):
    word = prefix + ([1] * d + [0]) * R + [1] * (d + 1) + [0]
    word += [bit for j in range(160) for bit in [1] * (d + 2 + j) + [0]]
    O = E = 0
    fpre = {}
    for bit in prefix:
        if bit:
            O += 1
        else:
            fpre[O] = fpre.get(O, 0) + (1 << E)
            E += 1
    P = Poly([1]) - poly_monomial(2, d)
    B = P * Poly([fpre.get(j, 0) for j in range(O + 1)]) + poly_monomial(1 << E, O + d)
    common = P.gcd(B)
    P, rem = divmod(P, common)
    require(not rem, 'not rem')
    B, rem = divmod(B, common)
    require(not rem and P[0], 'not rem and P[0]')
    r = max(P.degree(), B.degree())
    expected = O + (R + 1) * d
    require(expected > 2 * r, 'expected > 2 * r')
    Nnext = 2 * (expected - r)
    f = cs.word_coefficients(word, Nnext + 2)
    discrepancy = []
    for k in range(expected + 2):
        discrepancy.append(sum((int(P[i]) * f.get(k - i, 0) for i in range(P.degree() + 1) if i <= k)) - int(B[k]))
    first = next((k for k, v in enumerate(discrepancy) if v))
    require(first == expected, 'first == expected')
    sched = J.B8.normal_schedule(f, Nnext + 1)
    require(2 * r in sched and Nnext in sched, '2 * r in sched and Nnext in sched')
    require(not any((2 * r < N < Nnext for N in sched)), 'not any((2 * r < N < Nnext for N in sched))')
    weights = [2 ** j * 3 ** (r - j) for j in range(r + 1)]
    aa = sum((int(P[j]) * weights[j] for j in range(r + 1)))
    bb = aa + sum((int(B[j]) * weights[j] for j in range(r + 1)))
    content = gcd(aa, bb)
    z = (aa // content, bb // content)
    require(z[0] > 0 and z[1] > 0, 'z[0] > 0 and z[1] > 0')
    S = DB.setup(word, 2 * r)
    require(S, 'S')
    predicted = len(prefix) + d + R * (d + 1)
    S['prec'] = max(S['prec'], predicted + 128)
    S['src'] = cs.word_source(word, S['prec'])
    lift = G.lift_record(S, z, G.image_data(S))
    require(lift['nu'] == predicted, "lift['nu'] == predicted")
    require(not lift['actual_root'], "not lift['actual_root']")
    h = F(*(int(x, 16) for x in lift['h1_hex']))
    direct = F(sum((abs(int(P[j])) * weights[j] for j in range(r + 1))), content)
    require(h == direct, 'h == direct')
    row = dict(prefix=''.join(map(str, prefix)), depth=d, repetitions=R, rational_degree=r, first_discrepancy=first, normal_left=2 * r, normal_right=Nnext, primitive_pair=[hex(x) for x in z], exact_precision=predicted, full_lift=lift, exact_gain_log=predicted - log2(h.numerator) + log2(h.denominator))
    print('gap', len(prefix), d, R, 'normal', 2 * r, Nnext, 'precision', predicted, 'gain', row['exact_gain_log'], 'chi', lift['guard'], flush=True)
    return row

def run_all():
    rows = []
    for args in (([], 4, 8), ([], 8, 96), ([1, 0] * 10, 4, 16), (PB.orbit_prefix(63728127, 128), 8, 32)):
        rows.append(test(*args))
    require((3 ** 2 - 2 ** 3) * 1 - 1 == 0, '(3 ** 2 - 2 ** 3) * 1 - 1 == 0')
    require((5 ** 3 - 2 ** 7) * 5 + 15 == 0, '(5 ** 3 - 2 ** 7) * 5 + 15 == 0')
    require((-243, 1701) == (-243, 243 * 7), '(-243, 1701) == (-243, 243 * 7)')
    require(gcd(-243, 1701) == 243, 'gcd(-243, 1701) == 243')
    (HERE / 'gap_certificate.json').write_text(json.dumps(rows, indent=2) + '\n')
    print('all rational-gap and control checks passed', flush=True)
