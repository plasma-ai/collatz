"""Exact Fourier conditional projections of the original successor density.

No grid integral is used. Every displayed energy is a rational Parseval sum.
"""
from pathlib import Path
from itertools import combinations
import json
import importlib.util
from residual_filters import p, native_bank, check, BASE
from joint_windows import fast_extension
from flint import fmpq



def pure_modes(bank):
    result = set()
    for f in bank[1:]:
        if len(f) != 2: continue
        v, w = f
        if w == (-v[0], -v[1]) and f[v] == f[w]:
            result.add(max(v, w))
    return sorted(result)


def det(v, w): return v[0]*w[1]-v[1]*w[0]


def pair_project(f, v, w):
    D = det(v, w)
    check(D != 0, 'independent pure phase directions')
    out = {}
    for z, c in f.items():
        kn, ln = det(z, w), det(v, z)
        if kn % D or ln % D: continue
        k, l = kn//D, ln//D
        for a in (-1, 1):
            for b in (-1, 1):
                e = (a*k*v[0]+b*l*w[0], a*k*v[1]+b*l*w[1])
                out[e] = out.get(e, fmpq(0))+fmpq(c)/4
    return {e: c for e, c in out.items() if c}


def one_project(f, v):
    out = {}
    for z, c in f.items():
        if det(z, v): continue
        j = 0 if v[0] else 1
        if z[j] % v[j]: continue
        for a in (-1, 1):
            e = (a*z[0], a*z[1])
            out[e] = out.get(e, fmpq(0))+fmpq(c)/2
    return {e: c for e, c in out.items() if c}


def difference(f, g):
    return {v: f.get(v, 0)-g.get(v, 0) for v in f.keys() | g.keys()
            if f.get(v, 0) != g.get(v, 0)}


def dot(f, g): return sum((c*g.get(v, 0) for v, c in f.items()), fmpq(0))


def phase_box(m0, m1, N, minr):
    """Certify one open phase box; this is not numerical quadrature."""
    ls = max(sum(abs(h*c) for (h, d), c in f.items()) for f in (m0, m1))
    lu = max(sum(abs(d*c) for (h, d), c in f.items()) for f in (m0, m1))
    witnesses = []
    for j in range(4):
        for k in range(4):
            def at(f):
                return sum((c*(1, 0, -1, 0)[(h*j+d*k) % 4]
                            for (h, d), c in f.items()), fmpq(0))
            a, b = at(m0), at(m1)
            check(a >= 0 and b >= 0, 'conditional densities nonnegative at exact phase')
            for r in range(minr, N.bit_length()+1):
                threshold = 4**r
                margin = min(a-3*threshold, threshold-b)
                if margin <= 0: continue
                rs = min(fmpq(1, 10), margin/(4*max(ls, 1)))
                ru = min(fmpq(1, 10), margin/(4*max(lu, 1)))
                witnesses.append(dict(s_quarter_turn=j, u_quarter_turn=k, r=r,
                                      old_value=str(a), new_value=str(b),
                                      radius_s=str(rs), radius_u=str(ru),
                                      measure_lower=str(rs*ru/16),
                                      gain_lower=str(rs*ru/128)))
    return max(witnesses, key=lambda z: fmpq(z['gain_lower']), default=None)


def mul(f, g):
    out = {}
    for (h, d), c in f.items():
        for (k, e), b in g.items():
            v = (h+k, d+e)
            out[v] = out.get(v, fmpq(0))+c*b
    return {v: c for v, c in out.items() if c}


def geometric_trial(m, N, r, steps):
    """Two inverse-series terms, evaluated by three exact Fourier moments."""
    check(steps == 2, 'use moments instead of expanding large Fourier powers')
    lam = fmpq(1, 4**r)
    bound = 1+lam*N*N
    a, b = 2/bound-1/(bound*bound), -lam/(bound*bound)
    check([1-a, -b-lam*a, -lam*b] ==
          [(1-1/bound)**2, -2*(1-1/bound)*lam/bound, (lam/bound)**2],
          'exact inverse residual as a polynomial in the literal density')
    mi = {v: int(4*c) for v, c in m.items()}
    check(all(fmpq(mi[v], 4) == c for v, c in m.items()), 'quarter-integral projected coefficients')
    M2 = fmpq(sum(c*c for c in mi.values()), 16)
    M3 = fmpq(sum(c*b0*mi.get((-h-k, -d-e), 0)
                   for (h, d), c in mi.items() for (k, e), b0 in mi.items()), 64)
    cost = 1-2*(a+b*N)+a*a+2*a*b*N+b*b*M2
    cost += lam*(a*a*N+2*a*b*M2+b*b*M3)
    return dict(steps=steps, degree_bound=steps-1, terms=len(m),
                density_second_moment=str(M2), density_third_moment=str(M3),
                cost=str(cost), error_bound=str((1-1/bound)**(2*steps)))


def variance_certificate(N):
    """Even the largest total variance cannot make the crude bound pay."""
    K = N.bit_length()+4
    coeff = sum((fmpq(1, 4**r)**2/(1+fmpq(N*N, 4**r))**3
                 for r in range(K)), fmpq(0))
    # Each omitted coefficient is at most lambda_r^2.
    upper = (N**3-N**2)*(coeff+fmpq(16, 15*16**K))
    check(upper <= fmpq(12, 5*N), 'all-scale raw-variance bound is O(1/N)')
    return dict(N=N, through_scale=K-1, variance_budget=N**3-N**2,
                finite_plus_tail_upper=str(upper), universal_upper=str(fmpq(12, 5*N)))


def case(label, n, a, c, N, r, xs=None, starts=None, actual=True):
    if xs is None: xs, starts = p.complete_case(n, N+2, a, c)
    base = native_bank(xs, starts, N, r)
    modes = pure_modes(base)
    pairs = [(abs(det(v, w)), v, w) for v, w in combinations(modes, 2) if det(v, w)]
    ys = [p.step(x, a, c) for x in xs[:N]]
    bad = [t for t in range(N) if ys[t] != xs[t+1]]
    if actual: check(not bad, 'original source forcing')
    row = dict(label=label, n=str(n), a=a, c=c, N=N, r=r,
               base_dimension=len(base), pure_modes=modes,
               forcing_failures=bad)
    if not pairs:
        row['independent_pure_pair'] = False
        return row
    # Prefer a time direction first when available; the new spatial phase
    # then refines its literal packet density. Both remain original modes.
    pairs = [(D, w, v) if w[1] == 0 else (D, v, w) for D, v, w in pairs]
    D, v, w = min(pairs, key=lambda z: (z[1][1] != 0, z[0], z[1], z[2]))
    Y = dict(p.parity_counts(xs[:N], ys, N-1))
    m = pair_project(Y, v, w)
    m1 = one_project(Y, v)
    check(pair_project(m, v, w) == m, 'pair conditional projection is idempotent')
    check(one_project(m, v) == m1, 'nested pair-to-single conditional expectation')
    check(m[0, 0] == m1[0, 0] == N, 'exact density mass')
    check(dot(Y, m) == dot(m, m), 'conditional expectation orthogonality')
    diff = difference(m, m1)
    check(dot(diff, m1) == 0, 'nested refinement is orthogonal')
    check(dot(m, m)-dot(m1, m1) == dot(diff, diff), 'variance refinement credit')
    # Pair projection is multiplicative by a measurable projected character.
    for z in (v, w):
        phi = {z: fmpq(1), (-z[0], -z[1]): fmpq(1)}
        check(pair_project(mul(phi, Y), v, w) == mul(phi, m),
              'pull out the original retained pure phase')
    row.update(independent_pure_pair=True, v=v, w=w, lattice_index=D,
               fiber_multiplicity_bound=4*D, density_terms=len(Y),
               projected_terms=len(m), density_energy=str(dot(Y, Y)),
               projected_energy=str(dot(m, m)), one_mode_energy=str(dot(m1, m1)),
               variance_credit=str(dot(diff, diff)),
               all_degree_refinement_lower=str(fmpq(1, 4**r)**2*dot(diff, diff)/(1+fmpq(N*N, 4**r))**3),
               phase_refinement_box=phase_box(m1, m, N, r))
    if N <= 32:
        row['geometric_trial'] = geometric_trial(m, N, r, 2)
    return row


def run():
    cases = [('cycle', 1, 3, 1, 16, 2),
             ('source27_rank1', 27, 3, 1, 64, 4),
             ('source27_joint', 27, 3, 1, 80, 3),
             ('source27_late', 27, 3, 1, 128, 3),
             ('power', 2**16, 3, 1, 32, 2),
             ('odd_completion', (4**8-1)//3, 3, 1, 32, 2),
             ('signed5', 5, 3, -1, 16, 2),
             ('quinary13', 13, 5, 1, 10, 2),
             ('glide853', 2081751768559, 3, 1, 853, 4)]
    rows = []
    for x in cases:
        row = case(*x); rows.append(row)
        print(row['label']+': pure pair '+str(row['independent_pure_pair']), flush=True)
    xs = [4*(t+5)**2+1 for t in range(66)]
    rows.append(case('quadratic_nonorbit', 101, 3, 1, 64, 3, xs, list(range(65)), False))
    from lattice_control import tape, starts as tape_starts
    xs = tape(66)
    rows.append(case('full_lattice_nonorbit', 1, 3, 1, 32, 2, xs, tape_starts(xs), False))
    path = BASE/'evidence/util/source_mass_controls.py'
    spec = importlib.util.spec_from_file_location('formal_press', path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    bits = []; j = 0
    while len(bits) < 34:
        bits += mod.stage(j, 'L4901_k1')['word']; j += 1
    xs = [2-b for b in bits[:34]]
    starts = [t for t in range(33) if xs[t] == 1 or xs[t+1] == 2]
    rows.append(case('formal_marking', xs[0], 3, 1, 32, 2, xs, starts, False))
    certificates = [variance_certificate(N) for N in (1, 2, 3, 16, 32, 64, 80, 128, 853, 1024)]
    print('all exact conditional-algebra checks passed', flush=True)

    return dict(cases=rows, variance_certificates=certificates)
