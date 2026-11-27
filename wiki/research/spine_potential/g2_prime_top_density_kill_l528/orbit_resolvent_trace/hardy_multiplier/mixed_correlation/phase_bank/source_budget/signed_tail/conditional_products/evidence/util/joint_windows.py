"""Joint residual, exact Schur complement, and fixed-source window tests."""
from pathlib import Path
from math import gcd, lcm
import json
import sys
import importlib.util

from residual_filters import p, native_bank, product_centered, inner_form, check, BASE
from flint import fmpq, fmpq_mat, ctx
ctx.threads = 1


def fast_extension(old, new):
    """One exact row reduction, rather than one full rank computation per row."""
    candidates = old + [f for f in new if f not in old]
    if len(candidates) == len(old): return old.copy()
    coords = sorted({v for f in candidates for v in f})
    M = fmpq_mat([[f.get(v, 0) for f in candidates] for v in coords])
    R, rank = M.rref()
    pivots = []
    for i in range(rank):
        pivot = next(j for j in range(R.ncols()) if R[i, j])
        pivots.append(pivot)
    check(pivots[:len(old)] == list(range(len(old))), 'old bank remains independent and retained')
    return [candidates[j] for j in pivots]


p.independent_extension = fast_extension


def poly(bank, q):
    out = {}
    for j, f in enumerate(bank):
        for v, c in f.items():
            out[v] = out.get(v, fmpq(0)) + c*q[j, 0]
    return {v: c for v, c in out.items() if c}


def primitive(f):
    denom = 1
    for c in f.values():
        denom = lcm(denom, int(fmpq(c).denominator))
    out = {v: int(c*denom) for v, c in f.items()}
    content = 0
    for c in out.values(): content = gcd(content, c)
    return {v: c//content for v, c in out.items() if c}


def quadratic(base, previous=None):
    bank = p.independent_extension(previous or [{(0, 0): 1}], base[1:])
    new = []
    for i in range(1, len(base)):
        for j in range(i, len(base)):
            f, _ = product_centered(base[i], base[j])
            if f: new.append(f)
    return p.independent_extension(bank, new)


def direct(f, ys, lam):
    conv = {}
    for t, y in enumerate(ys, 1):
        for (h, d), c in f.items():
            v = (t+h, y+d)
            conv[v] = conv.get(v, fmpq(0)) + c
    return (1 - 2*f.get((0, 0), 0)
            + sum((c*c for c in f.values()), fmpq(0))
            + lam*sum((c*c for c in conv.values()), fmpq(0)))


def optimize(bank, base, ac, lam, ys):
    print('  optimize dimension '+str(len(bank)), flush=True)
    G = p.matrix(bank, ac, lam)
    q, w = p.solve(G)
    qp = poly(bank, q)
    trial = []
    for f in base[1:]:
        g, _ = product_centered(qp, f)
        if g: trial.append(primitive(g))
    print('  reduce '+str(len(trial))+' primitive residuals', flush=True)
    extended = p.independent_extension(bank, trial)
    gs = extended[len(bank):]
    if not gs:
        check(direct(qp, ys, lam) == w, 'direct empty-extension cost')
        return extended, q, w, dict(before=str(w), after=str(w), gain='0',
                                    new_directions=0, fixed_old_gain='0')
    C = fmpq_mat([[inner_form(f, g, ac, lam) for g in gs] for f in bank])
    D = fmpq_mat([[inner_form(f, g, ac, lam) for g in gs] for f in gs])
    print('  solve Schur dimension '+str(len(gs)), flush=True)
    Z = G.solve(C)
    S = D - C.transpose()*Z
    residual = -(C.transpose()*q)  # All g have mean zero.
    eta = S.solve(residual)
    gain = (residual.transpose()*eta)[0, 0]
    fixed = (residual.transpose()*D.solve(residual))[0, 0]
    oldcoef = q-Z*eta
    newq = fmpq_mat([[oldcoef[i, 0]] for i in range(oldcoef.nrows())]
                   + [[eta[i, 0]] for i in range(eta.nrows())])
    after = w-gain
    check(gain >= fixed >= 0, 'reoptimization improves simultaneous residual gain')
    check(direct(poly(extended, newq), ys, lam) == after, 'direct full Schur cost')
    check(after == 1-newq[0, 0], 'normal equation mean identity')
    return extended, newq, after, dict(before=str(w), after=str(after),
                                     gain=str(gain), fixed_old_gain=str(fixed),
                                     new_directions=len(gs))


def window(label, n, a, c, A, B, r, xs=None, starts=None, actual=True):
    if xs is None: xs, starts = p.complete_case(n, B+2, a, c)
    ys = [p.step(x, a, c) for x in xs[:B]]
    bad = [t for t in range(B) if ys[t] != xs[t+1]]
    if actual:
        check(not bad, 'actual original successor')
        check(A in starts and B in starts, 'both cuts full shallow')
        check(not any(A < t < B for t in starts), 'consecutive full shallow cuts')
    lam = fmpq(1, 4**r)
    acA = p.parity_counts(xs[:A], ys[:A], A-1)
    acB = p.parity_counts(xs[:B], ys, B-1)
    baseA = native_bank(xs, starts, A, r)
    bankA = quadratic(baseA)
    bankA, qA, wA, stepA = optimize(bankA, baseA, acA, lam, ys[:A])
    # Retain every old polynomial with its exact old coefficients.
    baseB = p.independent_extension(baseA, native_bank(xs, starts, B, r)[1:])
    bankB = quadratic(baseB, bankA)
    bankB, qB, wB, stepB = optimize(bankB, baseB, acB, lam, ys)
    fa, fb = poly(bankA, qA), poly(bankB, qB)
    d = fb.copy()
    for v, c0 in fa.items(): d[v] = d.get(v, 0)-c0
    d = {v: c0 for v, c0 in d.items() if c0}
    tangent = direct(fa, ys, lam)-wA
    gain = inner_form(d, d, acB, lam)
    check(wB-wA == tangent-gain, 'complete same-source signed window balance')
    if label == 'source27_joint' and (A, B, r) == (72, 74, 3):
        check(fmpq(33, 5000) < wB-wA < fmpq(67, 10000),
              'strict actual-source counterexample to local non-increase')
    return dict(label=label, n=str(n), a=a, c=c, A=A, B=B, r=r,
                full_pd_A=A in starts, full_pd_B=B in starts,
                bank_A=len(bankA), bank_B=len(bankB),
                w_A=str(wA), w_B=str(wB), difference=str(wB-wA),
                tangent=str(tangent), reoptimization_gain=str(gain),
                correction_A=stepA, correction_B=stepB,
                polynomial_degree_bound_A=3, polynomial_degree_bound_B=4,
                forcing_failures=bad)


def run():
    rows = []
    cases = [('cycle', 1, 3, 1, 14, 16, 2),
             ('source27_joint', 27, 3, 1, 72, 74, 3),
             ('power', 2**16, 3, 1, 30, 32, 2),
             ('odd_completion', (4**8-1)//3, 3, 1, 30, 32, 2),
             ('signed5', 5, 3, -1, 13, 16, 2),
             ('quinary13', 13, 5, 1, 7, 9, 2),
             ('glide', 2081751768559, 3, 1, 165, 166, 4)]
    only = []
    for case in cases:
        if only and case[0] not in only: continue
        print('starting '+case[0], flush=True)
        row = window(*case)
        rows.append(row)
        print(case[0]+': exact balance '+str(float(fmpq(row['difference'])))
              +', B residual Schur gain '+str(float(fmpq(row['correction_B']['gain']))), flush=True)
    controls = []
    if not only or 'quadratic_nonorbit' in only:
        xs = [4*(t+5)**2+1 for t in range(36)]
        controls.append(('quadratic_nonorbit', 101, 31, 32, xs, list(range(35))))
    if not only or 'full_lattice_nonorbit' in only:
        from lattice_control import tape, starts as tape_starts
        xs = tape(36)
        controls.append(('full_lattice_nonorbit', 1, 12, 14, xs, tape_starts(xs)))
    if not only or 'formal_marking' in only:
        path = BASE/'evidence/util/source_mass_controls.py'
        spec = importlib.util.spec_from_file_location('formal_joint', path)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        bits = []; j = 0
        while len(bits) < 36:
            bits += mod.stage(j, 'L4901_k1')['word']; j += 1
        xs = [2-b for b in bits[:36]]
        starts = [t for t in range(35) if xs[t] == 1 or xs[t+1] == 2]
        controls.append(('formal_marking', xs[0], 14, 16, xs, starts))
    for label, n, A, B, xs, starts in controls:
        print('starting '+label, flush=True)
        row = window(label, n, 3, 1, A, B, 2, xs, starts, False)
        rows.append(row)
        print(label+': exact balance '+str(float(fmpq(row['difference']))), flush=True)
    print('exact joint-window checks passed', flush=True)

    return rows
