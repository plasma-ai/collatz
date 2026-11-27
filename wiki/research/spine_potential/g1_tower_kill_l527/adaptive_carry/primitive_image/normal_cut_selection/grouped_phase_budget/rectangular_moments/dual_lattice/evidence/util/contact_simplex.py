"""Exact contact-dual simplex and a complete two-dimensional minimum.

Only rational arithmetic decides a pivot or a certificate. A rational
quadratic ellipse bounds the finite dual-lattice enumeration; this does not
sample a claimed global minimum. Generated output belongs under evidence/output/.
"""
from exact_checks import require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
import time
from flint import fmpq_mat
from first_tests import coefficients, source, word
from transference import gauss, dot, sqrtfloor, guarded_pair, verify_pair
OUT = Path(__file__).resolve().parents[1] / 'output'
sys.set_int_max_str_digits(0)

def fm(rows):
    return fmpq_mat([[str(x) for x in row] for row in rows])

def ff(x):
    return F(str(x))

def eye(n):
    return fmpq_mat([[int(i == j) for j in range(n)] for i in range(n)])

class ContactLP:

    def __init__(self, weighted, beta, N, D):
        self.n, self.L = (D + 1, N - D - 1)
        self.beta = beta[:self.n]
        self.A = fm([[weighted[k + l] for l in range(1, self.L + 1)] for k in range(self.n)])
        rr, rank = self.A.transpose().rref()
        require(rank == self.L, 'rank == self.L')
        pivots = [next((j for j in range(self.n) if rr[i, j])) for i in range(self.L)]
        self.C = fm([[self.A[k, l] for k in range(self.n)] + [-self.A[k, l] for k in range(self.n)] + [0] for l in range(self.L)] + [[1] * (2 * self.n + 1)])
        self.r, self.cols = (self.L + 1, 2 * self.n + 1)
        self.basis = pivots + [self.cols - 1]
        B = fm([[self.C[i, j] for j in self.basis] for i in range(self.r)])
        augmented = fm([[self.C[i, j] for j in range(self.cols)] + [int(i == self.L)] for i in range(self.r)])
        self.tab = B.solve(augmented)
        require(all((self.tab[i, self.cols] >= 0 for i in range(self.r))), 'all((self.tab[i, self.cols] >= 0 for i in range(self.r)))')
        self.total_pivots = 0

    def optimize(self, p, q):
        ell = [F(p) + q * x for x in self.beta]
        cost = ell + [-x for x in ell] + [F(0)]
        cf = fm([cost])
        pivots = 0
        seen = set()
        bland = False
        while True:
            basis_key = tuple(self.basis)
            if basis_key in seen:
                bland = True
            seen.add(basis_key)
            cb = fm([[cost[j] for j in self.basis]])
            reduced = cf - cb * fm([[self.tab[i, j] for j in range(self.cols)] for i in range(self.r)])
            eligible = [j for j in range(self.cols) if reduced[0, j] > 0]
            if not eligible:
                break
            entering = eligible[0] if bland else max(eligible, key=lambda j: reduced[0, j])
            options = [(self.tab[i, self.cols] / self.tab[i, entering], self.basis[i], i) for i in range(self.r) if self.tab[i, entering] > 0]
            require(options, 'bounded LP cannot have an improving ray')
            _, _, leaving = min(options)
            pivot = self.tab[leaving, entering]
            E = eye(self.r)
            for i in range(self.r):
                E[i, leaving] = 1 / pivot if i == leaving else -self.tab[i, entering] / pivot
            self.tab = E * self.tab
            self.basis[leaving] = entering
            pivots += 1
            require(pivots < 20000, 'finite safety cutoff, not an optimum')
            if pivots % 500 == 0:
                print('exact pivots', pivots, 'Bland fallback', bland, flush=True)
        self.total_pivots += pivots
        x = [F(0)] * self.cols
        for i, j in enumerate(self.basis):
            x[j] = ff(self.tab[i, self.cols])
        u = [x[k] - x[k + self.n] for k in range(self.n)]
        B = fm([[self.C[i, j] for j in self.basis] for i in range(self.r)])
        dual = B.transpose().solve(fm([[cost[j]] for j in self.basis]))
        lam = [ff(dual[i, 0]) for i in range(self.L)]
        Gamma = ff(dual[self.L, 0])
        require(Gamma > 0 and sum(map(abs, u)) == 1, 'Gamma > 0 and sum(map(abs, u)) == 1')
        require(all((sum((u[k] * ff(self.A[k, l]) for k in range(self.n))) == 0 for l in range(self.L))), 'all((sum((u[k] * ff(self.A[k, l]) for k in range(self.n))) == 0 for l in range(self.L)))')
        residual = [ell[k] - sum((ff(self.A[k, l]) * lam[l] for l in range(self.L))) for k in range(self.n)]
        require(max(map(abs, residual)) == Gamma, 'max(map(abs, residual)) == Gamma')
        require(dot(ell, u) == Gamma, 'dot(ell, u) == Gamma')
        return (Gamma, dict(p=str(p), q=str(q), Gamma=str(Gamma), u=list(map(str, u)), dual=list(map(str, lam)), residual=list(map(str, residual)), pivots=pivots, image=[str(sum(u)), str(dot(u, self.beta))]))

    def projected(self, v):
        vv = fm([[x] for x in v])
        projection = vv - self.A * (self.A.transpose() * self.A).solve(self.A.transpose() * vv)
        result = [ff(projection[i, 0]) for i in range(self.n)]
        require(all((sum((result[k] * ff(self.A[k, l]) for k in range(self.n))) == 0 for l in range(self.L))), 'all((sum((result[k] * ff(self.A[k, l]) for k in range(self.n))) == 0 for l in range(self.L)))')
        require(dot(result, result) == dot(result, v), 'dot(result, result) == dot(result, v)')
        return result

def run(kind, N, D):
    started = time.monotonic()
    w = word(kind)
    f = coefficients(w, N + 1)
    weighted = [F(c * 2 ** k, 3 ** k) for k, c in enumerate(f)]
    beta, acc = ([], F(1))
    for x in weighted:
        acc += x
        beta.append(acc)
    H = [t for t, bit in enumerate(w) if bit][N] + 1
    Q, rho = (1 << H, source(w[:H]))
    lp = ContactLP(weighted, beta, N, D)
    va = lp.projected([F(Q)] * (D + 1))
    vb = lp.projected([rho + x for x in beta[:D + 1]])
    v, z, cv, cz, steps = gauss(va, vb)
    require(dot(v, v) > 0, 'dot(v, v) > 0')
    pins = [(Q * c[0] + rho * c[1], c[1]) for c in (cv, cz)]
    records = []
    for p, q in pins:
        value, record = lp.optimize(p, q)
        records.append(record)
    B = min((F(r['Gamma']) for r in records))
    initial = B
    vv, vz, zz = (dot(v, v), dot(v, z), dot(z, z))
    perp = zz - vz * vz / vv
    require(perp > 0, 'perp > 0')
    radius2 = (D + 1) * B * B
    jb = sqrtfloor(radius2 / perp)
    ib = sqrtfloor(radius2 / vv) + 1
    candidates = []
    for j in range(-jb, jb + 1):
        center = -F(j) * vz / vv
        base = center.numerator // center.denominator
        for i in range(base - ib, base + ib + 2):
            if gcd(i, j) != 1:
                continue
            coords = [i * a + j * b for a, b in zip(cv, cz)]
            p, q = (Q * coords[0] + rho * coords[1], coords[1])
            if q < 0 or (q == 0 and p < 0):
                continue
            quadratic = i * i * vv + 2 * i * j * vz + j * j * zz
            if quadratic <= radius2:
                candidates.append((quadratic, p, q, i, j))
    candidates.sort()
    exclusions = []
    for quadratic, p, q, i, j in candidates:
        if quadratic > (D + 1) * B * B:
            exclusions.append([str(p), str(q), 'quadratic'])
            continue
        support_values = [abs(p * F(r['image'][0]) + q * F(r['image'][1])) for r in records]
        if max(support_values) >= B:
            exclusions.append([str(p), str(q), 'support', support_values.index(max(support_values))])
            continue
        value, record = lp.optimize(p, q)
        records.append(record)
        B = min(B, value)
    minimizer = min(records, key=lambda r: F(r['Gamma']))
    require(B == F(minimizer['Gamma']), "B == F(minimizer['Gamma'])")
    rho_gamma, rho_record = lp.optimize(rho, 1)
    require(B <= rho_gamma, 'B <= rho_gamma')
    proj1 = [x / Q for x in va]
    projbeta = [x - rho * y for x, y in zip(vb, proj1)]
    C = fm([[sum(proj1), sum(projbeta)], [dot(beta[:D + 1], proj1), dot(beta[:D + 1], projbeta)]])
    require(C[0, 1] == C[1, 0] and C.det() > 0, 'C[0, 1] == C[1, 0] and C.det() > 0')
    root_coeff = C.solve(fm([[1], [-rho]]))
    unit_coeff = C.solve(fm([[0], [Q]]))
    root = [ff(root_coeff[0, 0]) * x + ff(root_coeff[1, 0]) * y for x, y in zip(proj1, projbeta)]
    unit = [ff(unit_coeff[0, 0]) * x + ff(unit_coeff[1, 0]) * y for x, y in zip(proj1, projbeta)]
    pair, oddpair, construction = guarded_pair(root, unit, rho, Q)
    forms, gain = verify_pair(pair, beta[:D + 1], weighted, N, D, rho, Q, H, w)
    oddforms, oddgain = verify_pair(oddpair, beta[:D + 1], weighted, N, D, rho, Q, H, w)
    require(gain <= B, 'gain <= B')
    result = dict(kind=kind, N=N, D=D, H=H, rho=str(rho), exact_dual_minimum=str(B), minimizing_pin=[minimizer['p'], minimizer['q']], exact_source_dual=str(rho_gamma), initial_bound=str(initial), ellipse=dict(radius_squared=str(radius2), jbound=jb, ibound=ib, reduced_coordinate_columns=[cv, cz], reduced_gram=[[str(vv), str(vz)], [str(vz), str(zz)]], gauss_steps=steps), lp_certificates=records, source_lp_certificate=rho_record, candidate_count=len(candidates), exclusions=exclusions, paired_gain=str(gain), odd_multiple_paired_gain=str(oddgain), paired_forms=forms, odd_multiple_forms=oddforms, constructed_pair_meets_factor28=gain >= B / 28, construction=construction, quadratic_root_price=str(sum(map(abs, root)) * rho_gamma / Q), pivot_count=lp.total_pivots, seconds=time.monotonic() - started)
    (OUT / f'exact_contact_{kind}_{N}_{D}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(kind, N, D, 'exact dual minimum', float(B), 'fixed source dual', float(rho_gamma), 'LPs', len(records) + 1, 'candidates', len(candidates), 'pivots', lp.total_pivots, 'gain', float(gain), 'seconds', result['seconds'], flush=True)
    return result
