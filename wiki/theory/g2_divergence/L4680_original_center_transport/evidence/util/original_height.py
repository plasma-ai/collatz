"""Original-cone optimization and signed real variation, with exact guards.

All centers are auxiliary negative rationals. No source is refreshed.
The positive ternary and quinary maps have nonnegative prefix injection;
signed cycles are tested for the distinct algebraic scope separately.
"""
from checks import require
from fractions import Fraction as F
import json
from math import gcd, log2
from transport import HERE, EV, height, val, v2f, trace

def logf(x):
    return log2(x.numerator) - log2(x.denominator)

def prefix(n, t, p=3, sigma=1):
    x, k, aa = (n, 0, 0)
    for j in range(t):
        e = x % 2
        aa = p ** e * aa + sigma * e * 2 ** j
        k += e
        x = (p * x + sigma) // 2 if e else x // 2
    require(F(x) == F(p ** k * n + aa, 2 ** t), 'original_height: obligation 26')
    return (x, k, aa)

def cone_candidate(n, t, K, p=3):
    """The exact optimum when the stated large-precision conditions hold."""
    x, k, aa = prefix(n, t, p)
    beta, modulus = (F(aa, p ** k), 2 ** (t + K))
    ratio = modulus / (F(n) + beta)
    require(beta >= 0 and ratio > 1, 'original_height: obligation 35')
    ceiling = (ratio.numerator + ratio.denominator - 1) // ratio.denominator
    v = ceiling - 1
    if v % 2 == 0:
        v -= 1
    u = modulus - n * v
    require(v > 0 and u > beta * v and (gcd(u, v) == 1), 'original_height: obligation 42')
    zeta = F(-u, v)
    xi = (p ** k * zeta + aa) / 2 ** t
    lower = modulus * (1 + beta) / (n + beta)
    hh = u + v
    require(zeta < -beta and xi < 0, 'original_height: obligation 47')
    require(zeta.denominator % 2 and xi.denominator % 2, 'original_height: obligation 48')
    require(v2f(n - zeta) == t + K and v2f(F(x) - xi) == K, 'original_height: obligation 49')
    if n == 1:
        require(hh == lower == modulus, 'original_height: obligation 51')
    else:
        require(lower < hh <= lower + 2 * (n - 1), 'original_height: obligation 53')
    optimum = lower >= 2 * (n - 1)
    if optimum:
        require(n == 1 or hh <= 2 * lower, 'original_height: obligation 56')
    return dict(zeta=zeta, xi=xi, beta=beta, height=hh, lower=lower, optimum=optimum, x=x, k=k, aa=aa)

def brute_cone(n, t, K, candidate, p=3):
    """Exhaust every odd denominator that can beat the displayed height."""
    beta = candidate['beta']
    modulus = 2 ** (t + K)
    best = candidate['height']
    witness = candidate['zeta']
    for v in range(1, best, 2):
        u = -n * v % modulus
        if u == 0:
            u = modulus
        if u <= beta * v:
            need = (beta * v - u) / modulus
            u += (need.numerator // need.denominator + 1) * modulus
        if u + v < best and gcd(u, v) == 1:
            best, witness = (u + v, F(-u, v))
    if candidate['optimum']:
        require(best == candidate['height'], 'original_height: obligation 78')
    return (best, witness)

def bounded_local_center(x, K):
    modulus = 2 ** K
    residue = x % modulus
    xi = F(-(modulus - residue), modulus + 1)
    require(-1 < xi < 0 and xi.denominator % 2, 'original_height: obligation 86')
    require(v2f(F(x) - xi) >= K, 'original_height: obligation 87')
    require(height(xi) <= 2 * modulus + 1, 'original_height: obligation 88')
    return xi

def bounded_path(tr, cuts):
    centers = []
    for t, K in cuts:
        s = tr[t]
        xi = bounded_local_center(s['x'], K)
        beta = F(s['ax'], 3 ** s['ox'])
        zeta = -beta + xi / s['px']
        deposit = F(s['ey'], 3 ** s['oy']) / F(43, 64)
        chi = zeta + deposit
        require(zeta < -beta, 'original_height: obligation 101')
        require(v2f(tr[0]['x'] - zeta) >= t + K, 'original_height: obligation 102')
        require(v2f(s['q'] - xi) >= K, 'original_height: obligation 103')
        centers.append((t, K, zeta, chi, beta, -xi / s['px'], deposit))
    variation = sum((abs(b[2] - a[2]) for a, b in zip(centers, centers[1:])))
    endpoint = centers[-1][4] - centers[0][4]
    bound = endpoint + sum((a[5] + b[5] for a, b in zip(centers, centers[1:])))
    require(variation <= bound, 'original_height: obligation 108')
    mixed = sum((abs(b[3] - a[3]) for a, b in zip(centers, centers[1:])))
    require(mixed <= bound + centers[-1][6] - centers[0][6], 'original_height: obligation 110')
    signs = {'negative': 0, 'zero': 0, 'positive': 0}
    for a, b in zip(centers, centers[1:]):
        signs['positive' if b[2] > a[2] else 'negative' if b[2] < a[2] else 'zero'] += 1
    return dict(cuts=len(cuts), original_real_variation=str(variation), original_real_bound=str(bound), drift_signs=signs, first_shadow_pullback=str(centers[0][3]), last_shadow_pullback=str(centers[-1][3]), local_height_bits=[log2(height(bounded_local_center(tr[t]['x'], K))) for t, K in cuts])

def main():
    small = 0
    optimal = 0
    for p in (3, 5):
        for n in range(1, 61):
            for t in range(9):
                for K in range(1, 10 - t):
                    x, k, aa = prefix(n, t, p)
                    if 2 ** (t + K) <= n + F(aa, p ** k):
                        continue
                    cand = cone_candidate(n, t, K, p)
                    brute_cone(n, t, K, cand, p)
                    small += 1
                    optimal += cand['optimum']
    variation_checks = 0
    for n in range(2, 101):
        rows = []
        t0 = 2 * n.bit_length() + 2
        for t in range(t0, t0 + 30):
            K = 3
            cand = cone_candidate(n, t, K)
            require(cand['optimum'], 'original_height: obligation 144')
            coeff = (1 + cand['beta']) / (n + cand['beta'])
            factor = F(cand['height'], 2 ** (t + K)) / coeff
            require(1 <= factor <= 1 + F(2 * n * (n - 1), 2 ** (t + K)), 'original_height: obligation 147')
            rows.append((coeff, factor))
        require(all((a[0] <= b[0] for a, b in zip(rows, rows[1:]))), 'original_height: obligation 149')
        variation_checks += len(rows) - 1
    obj = json.loads((EV / 'assets/circuits.json').read_text())
    n, m = (int(obj['final']['n']), int(obj['final']['source']))
    tr = trace(n, m, 785)
    cuts = [(s['t'], val(s['y'] + 1, 2)) for s in tr if s['y'] % 2 and (s['t'] == 0 or tr[s['t'] - 1]['y'] % 2 == 0) and (s['q'] > 0) and (s['b'] < 0)]
    path = bounded_path(tr, cuts)
    late = []
    for t, K in ((2 * n.bit_length() + 8, 1), (2 * n.bit_length() + 40, 32), (2 * n.bit_length() + 80, 112)):
        c = cone_candidate(n, t, K)
        require(c['optimum'], 'original_height: obligation 161')
        late.append(dict(clock=t, K=K, original_bits=n.bit_length(), optimal_height_bits=log2(c['height']), main_height_bits=logf(c['lower']), original_denominator_v3=val(c['zeta'].denominator, 3), local_denominator_v3=val(c['xi'].denominator, 3), local_height_bits=log2(height(c['xi'])), exact_precision=v2f(F(n) - c['zeta'])))
    whole = []
    previous = None
    for L in (2 * n.bit_length() + 9, 2 * n.bit_length() + 72, 2 * n.bit_length() + 192):
        c = cone_candidate(n, L, 0)
        require(c['optimum'], 'original_height: obligation 176')
        xi = c['zeta']
        x = n
        for j in range(L):
            e = x % 2
            require(xi < 0 and xi.denominator % 2 and (xi.numerator % 2 == e), 'original_height: obligation 181')
            xi = (3 * xi + 1) / 2 if e else xi / 2
            x = (3 * x + 1) // 2 if e else x // 2
        require(xi == c['xi'] and xi < 0, 'original_height: obligation 184')
        if previous is not None:
            L0, z0 = previous
            require(v2f(c['zeta'] - z0) == L0, 'original_height: obligation 187')
        previous = (L, c['zeta'])
        whole.append(dict(precision=L, optimal_height_bits=log2(c['height']), negative_at_all_matched_cuts=True, contact_quotient=(n * c['zeta'].denominator - c['zeta'].numerator) // 2 ** L))
    result = dict(small_complete_searches=small, certified_optima=optimal, monotone_main_term_checks=variation_checks, stress_bounded_centers=path, late_same_original=late, whole_word_sign_guards=whole)
    require((small, optimal, variation_checks) == (4086, 937, 2871),
            'original-height comparison domains')
    require(path['cuts'] == 57 and path['drift_signs'] ==
            {'negative': 56, 'zero': 0, 'positive': 0}, 'bounded-real-center finite drift')
    (HERE / 'original_height.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'stress_bounded_centers'}, indent=2))
    print('stress bounded centers', path['cuts'], path['drift_signs'])
if __name__ == '__main__':
    main()
