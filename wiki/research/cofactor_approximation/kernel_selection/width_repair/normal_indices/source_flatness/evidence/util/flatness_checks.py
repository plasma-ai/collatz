"""Exact tests of source flatness, dual minima and fixed-width coherence.

Finite binary sources are never claimed infinite.
"""
import json
import math
import random
import sys
from fractions import Fraction as Q
from pathlib import Path
import flint
ROOT = Path(__file__).resolve().parents[9]
OUT = Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0, str(ROOT / 'wiki/research/cofactor_approximation/kernel_selection/width_repair/evidence/util'))
from width_tools import kernel

def ternary(b0, n):
    b, eps = ([b0], [])
    for _ in range(n):
        e = -4 * b[-1] % 3
        eps.append(e)
        b.append((4 * b[-1] + e) // 3)
    return (eps, b, [b[i] + eps[i] for i in range(n)])

def binary(eps):
    p, q, R = (243, 128, 115)
    mod = q ** len(eps)
    a = -R * sum((e * pow(q, i, mod) * pow(pow(p, i + 1, mod), -1, mod) for i, e in enumerate(eps))) % mod
    b0 = a + mod * ((-9 - a) * pow(mod, -1, R) % R)
    b = [b0]
    for e in eps:
        top = p * b[-1] + R * e
        if not top % q == 0:
            raise AssertionError('exact evidence check failed')
        b.append(top // q)
    return (eps, b, [b[i] + eps[i] for i in range(len(eps))])

def data(eps, w, m, d, p, q, dual=False):
    M, K = kernel(eps, m, d)
    psi = [sum((f[i] * w[i] for i in range(d + 1))) for f in K]
    pmin = math.gcd(*psi) if psi else 0
    if not pmin % q ** m == 0:
        raise AssertionError('the actual affine source supplies q^m, not only q^(m-1)')
    row = dict(m=m, d=d, rank=int(M.rank()), k=len(K), psi_min=pmin, normalized=pmin // q ** m, zero_values=psi.count(0))
    if not dual or not pmin:
        return row
    G = flint.fmpz_mat([[sum((x * y for x, y in zip(f, g))) for g in K] for f in K])
    det = int(G.det())
    adj = flint.fmpz_mat([[int(v) for v in r] for r in (det * G.inv()).tolist()])
    ell2 = Q(sum((int(adj[i, j]) * psi[i] * psi[j] for i in range(len(K)) for j in range(len(K)))), det * pmin * pmin)
    bound2 = Q(sum((x * x for x in w[:d + 1])), q ** (2 * m))
    if not ell2 <= bound2:
        raise AssertionError('exact evidence check failed')
    R = adj.lll(rep='gram', gram='exact')
    S = [[Q(int(R[i, j]), det) for j in range(len(K))] for i in range(len(K))]
    gs = []
    for j in range(len(K)):
        pivot = S[j][j]
        if not pivot > 0:
            raise AssertionError('exact evidence check failed')
        gs.append(pivot)
        for i in range(j + 1, len(K)):
            for k in range(i, len(K)):
                S[i][k] -= S[i][j] * S[k][j] / pivot
                S[k][i] = S[i][k]
    certified = gs[0] == ell2 and all((z >= ell2 for z in gs[1:]))
    row.update(ell_squared=str(ell2), dual_first_squared=str(gs[0]), shortest_certified=certified, min_later_gs_ratio=str(min(gs[1:]) / ell2) if len(gs) > 1 else None, ell_rate=0.5 * math.log2(ell2) / m)
    return row

def transition(eps, w, m, d):
    _, K = kernel(eps, m, d)
    psi = [sum((f[i] * w[i] for i in range(d + 1))) for f in K]
    delta = [sum((f[i] * (eps[i + m] - eps[i]) for i in range(d + 1))) for f in K]
    old = math.gcd(*psi) if psi else 0
    dg = math.gcd(*delta) if delta else 0
    minors = [psi[i] * delta[j] - psi[j] * delta[i] for i in range(len(K)) for j in range(i + 1, len(K))]
    area = math.gcd(*minors) if minors else 0
    predicted = old if dg == 0 else area // dg
    _, Knext = kernel(eps, m + 1, d)
    newvals = [sum((f[i] * w[i] for i in range(d + 1))) for f in Knext]
    observed = math.gcd(*newvals) if newvals else 0
    if not observed == predicted:
        raise AssertionError('exact two-functional image-lattice formula')
    return dict(m=m, d=d, old=old, new=observed, delta_gcd=dg, determinant_gcd=area, psi=psi, delta=delta)

def direction(eps, w, m, d, p, q):
    _, K = kernel(eps, m, d)
    psi = [sum((f[i] * w[i] for i in range(d + 1))) for f in K]
    if not any(psi):
        return dict(m=m, d=d, zero_source=True)
    ev = [p ** i * q ** (d - i) for i in range(d + 1)]
    z = [sum((f[i] * ev[i] for i in range(d + 1))) for f in K]
    G = flint.fmpz_mat([[sum((x * y for x, y in zip(f, g))) for g in K] for f in K])
    det = int(G.det())
    adj = flint.fmpz_mat([[int(v) for v in r] for r in (det * G.inv()).tolist()])
    dot = lambda a, b: sum((int(adj[i, j]) * a[i] * b[j] for i in range(len(K)) for j in range(len(K))))
    pp, pz, zz = (dot(psi, psi), dot(psi, z), dot(z, z))
    if zz == 0:
        return dict(m=m, d=d, zero_evaluation=True)
    sin2 = 1 - Q(pz * pz, pp * zz)
    if not 0 <= sin2 <= 1:
        raise AssertionError('exact evidence check failed')
    return dict(m=m, d=d, sine_squared=str(sin2), log2_sine_squared=math.log2(sin2.numerator) - math.log2(sin2.denominator) if sin2 else None)

def main():
    out = {}
    eps, b, w = ternary(3 ** 8, 32)
    plateau = [data(eps, w, m, 2, 4, 3) for m in range(2, 7)]
    if not all((x['psi_min'] == 3 ** 6 for x in plateau)):
        raise AssertionError('exact evidence check failed')
    out['plateau'] = {'b0': b[0], 'w_prefix': w[:3], 'rows': plateau}
    eps, b, w = ternary(13, 40)
    small = [data(eps, w, m, 10, 4, 3) for m in (10, 11)]
    if not [r['rank'] for r in small] == [9, 10]:
        raise AssertionError('exact evidence check failed')
    if not [r['psi_min'] for r in small] == [3 ** 11, 3 ** 11]:
        raise AssertionError('exact evidence check failed')
    out['small_full_rank_counterexample'] = {'b0': 13, 'eps': eps, 'b': b, 'w': w, 'rows': small, 'transition': transition(eps, w, 10, 10)}
    coherence = []
    for b0 in (1, 2, 3, 5, 17, 106):
        eps, b, w = ternary(b0, 100)
        for d in (8, 16, 24):
            rows = [data(eps, w, m, d, 4, 3) for m in range(2, d + 2)]
            for prev, cur in zip(rows, rows[1:]):
                a, c = (prev['psi_min'], cur['psi_min'])
                if a:
                    if not c % a == 0:
                        raise AssertionError('exact evidence check failed')
                cur['ratio'] = c // a if a else None
            coherence.append({'b0': b0, 'd': d, 'rows': rows})
    out['coherence_ternary'] = coherence
    eps, b, w = ternary(106, 100)
    out['full_rank_plateau_transition'] = transition(eps, w, 24, 24)
    out['transition_tests'] = [transition(eps, w, m, d) for d in (8, 16, 24) for m in range(2, d + 1)]
    rng = random.Random(9264)
    finite = []
    for label, eps in [('random', [rng.randrange(2) for _ in range(100)]), ('period_defect', [int(i % 7 in (0, 2, 3)) ^ int(i == 35) for i in range(100)])]:
        eps, b, w = binary(eps)
        rows = [data(eps, w, m, 24, 243, 128) for m in range(2, 26)]
        for prev, cur in zip(rows, rows[1:]):
            a, c = (prev['psi_min'], cur['psi_min'])
            if a:
                if not c % a == 0:
                    raise AssertionError('exact evidence check failed')
            cur['ratio'] = c // a if a else None
        finite.append({'label': label, 'b0': b[0], 'tape': eps, 'rows': rows})
    out['coherence_binary_finite'] = finite
    angles = []
    eps, b, w = ternary(106, 100)
    angles.append({'family': 'ternary_106', 'rows': [direction(eps, w, m, 24, 4, 3) for m in range(12, 26)]})
    for f in finite:
        eps, b, w = binary(f['tape'])
        angles.append({'family': f['label'], 'rows': [direction(eps, w, m, 24, 243, 128) for m in range(12, 26)]})
    out['direction_angles'] = angles
    eps, b, w = ternary(106, 200)
    dual = [data(eps, w, m, 2 * m, 4, 3, True) for m in range(8, 49, 4)]
    out['dual_certification'] = dual
    survival = []
    for p, q, c in ((243, 128, -9), (9, 8, 0), (2187, 2048, 0)):
        maxsteps = 0
        witness = None
        for v0 in range(1, 100001):
            v = v0
            steps = 0
            while steps < 100:
                e = (-p * v - c) % q
                if e > 1:
                    break
                if not sum(((p * v + c + a) % q == 0 for a in (0, 1))) == 1:
                    raise AssertionError('exact evidence check failed')
                v = (p * v + c + e) // q
                steps += 1
            if steps > maxsteps:
                maxsteps, witness = (steps, v0)
        survival.append(dict(p=p, q=q, c=c, max_blocks=maxsteps, witness=witness, source_bound=100000))
    out['deterministic_extension'] = survival
    (OUT / 'flatness_checks.json').write_text(json.dumps(out, indent=2) + '\n')
    print('constant psi_min plateau:', [r['psi_min'] for r in plateau])
    bad = [(c['b0'], c['d'], r['m'], r['rank'], r['ratio']) for c in coherence for r in c['rows'][1:] if r['ratio'] is not None and r['ratio'] % 3]
    print('ternary q-growth counterexamples:', bad[:20], '; total', len(bad))
    print('certified source dual minima:', [(r['m'], r['shortest_certified']) for r in dual])
    print('deterministic extension:', survival)
if __name__ == '__main__':
    main()
