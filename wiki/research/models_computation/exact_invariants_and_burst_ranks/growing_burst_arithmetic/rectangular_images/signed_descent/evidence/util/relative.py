"""Exact source-relative image lattice and full preimage accounting.

Author finite evidence only. All rows of the saturated kernel enter each HNF.
No selected short basis is treated as a bound on all affordable vectors.
"""

def emit(**record):
    print(json.dumps(record))
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat
from .descent import native, rows, kk, image, need, norm, logq
from .windows import short_chain
from .held import v2
WITNESS = json.loads((Path(__file__).resolve().parents[1] / 'assets/native_cumulative.json').read_text())

def nearest_integer(x):
    x = F(x)
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)

def reduce_coset(p, zero_basis):
    """Exact nearest-plane reduction; upper bound, never an optimum claim."""
    if not zero_basis:
        return p
    reduced = [list(map(int, r)) for r in fmpz_mat(zero_basis).lll().tolist()]
    need(fmpz_mat(reduced).hnf() == fmpz_mat(zero_basis).hnf(), 'whole affine coset lattice retained')
    stars = []
    lengths = []
    for b in reduced:
        v = list(map(F, b))
        for w, s in zip(stars, lengths):
            coefficient = sum((F(a) * c for a, c in zip(b, w))) / s
            v = [a - coefficient * c for a, c in zip(v, w)]
        stars.append(v)
        lengths.append(sum((a * a for a in v)))
    out = list(p)
    for b, w, s in reversed(list(zip(reduced, stars, lengths))):
        coefficient = nearest_integer(sum((F(a) * c for a, c in zip(out, w))) / s)
        out = [a - coefficient * c for a, c in zip(out, b)]
    return out

def relative(data, n, t):
    P, Q = (data['multiplier'] ** 5, 128)
    lam = F(Q, P)
    bs = kk(rows(data, n, t, lam), n + 1)
    ir = [image(data, p, n, t, lam) for p in bs]
    den_exp = max((5 * i + data['K'][2 * (n + 1 - i)] for i in range(n + 1)))
    D = data['multiplier'] ** den_exp
    V = data['V']
    mat = fmpz_mat([[int(D * (z['A'] * V + z['B'])), int(D * z['A'])] for z in ir])
    H, U = mat.hnf(transform=True)
    need(H == U * mat and abs(int(U.det())) == 1, 'whole-image unimodular HNF transformation')
    nonzero = [i for i in range(H.nrows()) if any((H[i, j] for j in range(2)))]
    if len(nonzero) != 2:
        return {'n': n, 't': t, 'rank': len(nonzero)}
    d, r, h = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    need(d > 0 and h > 0 and (H[1, 0] == 0), 'relative HNF orientation')
    need(all((not any((H[i, j] for j in range(2))) for i in range(2, H.nrows()))), 'relative HNF rank')
    lifts = []
    for j in range(2):
        p = [sum((int(U[j, k]) * bs[k][i] for k in range(len(bs)))) for i in range(n + 1)]
        rr = image(data, p, n, t, lam)
        need(int(D * rr['A']) == (r if j == 0 else h), 'paid HNF slope lift')
        need(int(D * (V * rr['A'] + rr['B'])) == (d if j == 0 else 0), 'paid HNF evaluation lift')
        lifts.append(p)
    beta = min((7 * i + data['a'][2 * (n + t + 1 - i)] for i in range(n + 1)))
    need(v2(d) >= beta, 'whole-image native valuation')
    det = d * h
    minors = [abs(int(mat[i, 0] * mat[j, 1] - mat[i, 1] * mat[j, 0])) for i in range(mat.nrows()) for j in range(i)]
    need(math.gcd(*minors) == det, 'all image minors equal HNF index')
    image_parities = {(int(mat[i, 1]) % 2, int(mat[i, 0]) // 2 ** beta % 2) for i in range(mat.nrows())}
    nonzero_parities = image_parities - {(0, 0)}
    parity_rank = 0 if not nonzero_parities else 1 if len(nonzero_parities) == 1 else 2
    extra_index = v2(h) + v2(d) - beta
    need((parity_rank == 2) == (extra_index == 0), 'arbitrary-conductor odd-saturation criterion')
    odd_h = h >> v2(h)
    odd_d = d >> v2(d)
    zeros = lifts[1]
    p = lifts[0]
    pe = image(data, p, n, t, lam)
    affine_zero = kk(rows(data, n, t, lam, True), n + 1)
    shorter = [reduce_coset(x, affine_zero) for x in lifts]
    shorter_images = [image(data, x, n, t, lam) for x in shorter]
    for j, x in enumerate(shorter_images):
        need(int(D * x['A']) == (r if j == 0 else h), 'reduced coset keeps slope')
        need(int(D * (V * x['A'] + x['B'])) == (d if j == 0 else 0), 'reduced coset keeps source evaluation')
    T = n + t + 1
    qT = data['q'][2 * T]
    remainder = max((abs(lam ** i * (data['q'][2 * (T - i)] - qT)) for i in range(n + 1)))
    need(remainder > 0, 'rank-two relative remainder')
    zero_lower = abs(V + qT) * h / (D * remainder)
    escape_lower = abs(F(d) - (V + qT) * r) / (D * remainder)
    need(norm(shorter[1]) >= zero_lower, 'all-zero-fiber height lower bound')
    need(norm(shorter[0]) >= escape_lower, 'prescribed escaping image height lower bound')
    source_zero_basis = [shorter[1]] + affine_zero
    source_zero_exact = kk(rows(data, n, t, lam) + [[lam ** i * (V + data['q'][2 * (T - i)]) for i in range(n + 1)]], n + 1)
    need(fmpz_mat(source_zero_basis).hnf() == fmpz_mat(source_zero_exact).hnf(), 'retained rows generate the entire source-zero lattice')
    first_fiber = reduce_coset(shorter[0], source_zero_basis)
    first_image = image(data, first_fiber, n, t, lam)
    need(int(D * (V * first_image['A'] + first_image['B'])) == d, 'full source-zero reduction keeps least positive evaluation')
    smallest_nonzero_slope = h if not r else min(r, h - r)
    axis_dominates = smallest_nonzero_slope * V > 2 * d
    all_fiber_gain_bound = None
    if axis_dominates and data['multiplier'] == 3 and (data['carry'] == 1):
        all_fiber_gain_bound = 0.0 if r == 0 else logq(F(d, smallest_nonzero_slope * V - d))
        oa, oc = first_image['a'], first_image['a'] + 2**data['word'][0][0]*first_image['c']
        content = math.gcd(oa,oc)
        original_certificate = first_image['cert'] + data['word'][0][0] - v2(content)
        gain_power = F(2)**original_certificate / ((abs(oa)+abs(oc))//content)
        exact_bound = F(1) if r == 0 else F(d,smallest_nonzero_slope*V-d)
        need(gain_power <= exact_bound, 'entire least-evaluation fiber exact upper bound')
    k0 = data['word'][0][0]
    original_rows = []
    for a, e in ((r, d), (h, 0)):
        c = e - a * V
        original_rows.append([a * (data['multiplier'] - 2), a * data['carry'] + 2 ** k0 * c])
    red, trans = fmpz_mat(original_rows).lll(transform=True)
    need(red == trans * fmpz_mat(original_rows) and abs(int(trans.det())) == 1, 'whole original unimodular image lattice reduction')
    lifted = []
    for j in range(2):
        lifted.append([sum((int(trans[j, k]) * shorter[k][i] for k in range(2))) for i in range(n + 1)])
    candidates = []
    for alpha, beta_coefficient in ((1, 0), (0, 1), (1, 1), (1, -1)):
        p = [alpha * a + beta_coefficient * b for a, b in zip(*lifted)]
        p = reduce_coset(p, affine_zero)
        rr = image(data, p, n, t, lam)
        if rr.get('source_zero', True):
            continue
        evaluation = int(D * (V * rr['A'] + rr['B']))
        need(evaluation % d == 0, 'whole-image quotient retained')
        candidates.append({'original_gain': rr['original_gain'], 'lift_bits': math.log2(norm(p)), 'evaluation_multiple': str(evaluation // d), 'primitive_a': str(rr['a']), 'primitive_c': str(rr['c']), 'raw_certificate': rr['raw']})
    need(candidates, 'rank two has a tested nonzero image')
    best = max(candidates, key=lambda c: c['original_gain'])
    return {'n': n, 't': t, 'rank': 2, 'beta': beta, 'v2_d': v2(d), 'v2_h': v2(h), 'log2_d': math.log2(d), 'log2_h': math.log2(h), 'odd_d': str(odd_d), 'odd_h': str(odd_h), 'd': str(d), 'h': str(h), 'r': str(r), 'image_excess_bits': math.log2(det) - beta, 'source_relative_mod2_rank': parity_rank, 'odd_saturated_extra_index': extra_index, 'evaluation_excess_bits': math.log2(d) - beta, 'hnf_escape_lift_bits': math.log2(norm(p)), 'hnf_zero_lift_bits': math.log2(norm(zeros)), 'reduced_escape_lift_bits': math.log2(norm(shorter[0])), 'reduced_zero_lift_bits': math.log2(norm(shorter[1])), 'zero_fiber_lower_bits': logq(zero_lower), 'escape_fiber_lower_bits': logq(escape_lower) if escape_lower else None, 'least_evaluation_lift_bits': math.log2(norm(first_fiber)), 'least_evaluation_primitive_gain': first_image['gain'], 'least_evaluation_original_gain': first_image['original_gain'], 'least_evaluation_raw_certificate': first_image['raw'], 'axis_dominates_least_evaluation': axis_dominates, 'all_least_evaluation_original_gain_bound': all_fiber_gain_bound, 'best_reduced_full_image_candidate': best, 'hnf_escape_original_gain': pe['original_gain'], 'hnf_escape_primitive_gain': pe['gain']}

def run():
    cases = [('native_volume_counterexample', int(WITNESS['original']), 12, 3, 1), ('actual27', 27, 6, 3, 1), ('mersenne40', 17 * 2 ** 40 - 1, 6, 3, 1), ('primitive_short4', short_chain(4)[0], 6, 3, 1), ('primitive_short8', short_chain(8)[0], 6, 3, 1), ('minus5', 5, 3, 3, -1), ('minus17', 17, 3, 3, -1), ('five13', 13, 3, 5, 1), ('five17', 17, 3, 5, 1)]
    for name, original, m, mult, carry in cases:
        data = native(original, 2 * m, mult, carry)
        ladder = [relative(data, 2 * m - t - 1, t) for t in range(m)]
        if name == 'native_volume_counterexample':
            need(all((z['r'] == '0' and z['axis_dominates_least_evaluation'] and (z['all_least_evaluation_original_gain_bound'] == 0) for z in ladder[:-1])), 'whole first eleven least-evaluation fibers have gain at most zero')
            need(ladder[-1]['axis_dominates_least_evaluation'] and ladder[-1]['all_least_evaluation_original_gain_bound'] < 0, 'terminal least-evaluation fiber has strictly negative gain')
        emit(**{'case': name, 'original': str(original), 'V': str(data['V']), 'm': m, 'ladder': ladder})
