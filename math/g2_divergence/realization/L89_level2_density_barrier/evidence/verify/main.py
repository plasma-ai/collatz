#!/usr/bin/env python3
"""Final fixed legs: tie structure + rigorous minimality for the 24."""
import sys
from fractions import Fraction

LAM = Fraction(191, 250)

def lifts(a):
    c = (2 * a + 1) % 9
    return [(c // 3 + j * 3) % 9 for j in range(3)]

def t_mat(sigma, idx=None):
    n = 9 if idx is None else len(idx)
    pos = {a: i for i, a in enumerate(idx)} if idx else None
    T = [[Fraction(0)] * n for _ in range(n)]
    for a in range(9):
        tgts = [((2 * a) % 9, Fraction(1, 2))]
        if a in sigma:
            tgts.append((sigma[a], Fraction(3, 2)))
        for b, wgt in tgts:
            if idx is None:
                T[b][a] += wgt
            elif a in pos and b in pos:
                T[pos[b]][pos[a]] += wgt
    return T

def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]

def trace_pow(T, L):
    P, base, n = None, T, L
    while n:
        if n & 1:
            P = base if P is None else mat_mul(P, base)
        base = mat_mul(base, base) if n > 1 else base
        n >>= 1
    return sum(P[i][i] for i in range(len(P)))

def apply(T, v):
    n = len(T)
    return [sum(T[i][j] * v[j] for j in range(n)) for i in range(n)]

def main():
    ok = True
    sigma_star = {1: 4, 4: 0, 7: 2}
    ties = [{1: 4, 4: 3, 7: 2}, {1: 4, 4: 6, 7: 2}]

    # LEG 1 (fixed): live-block C-W two-sided bracket for sigma*
    live = [1, 2, 4, 5, 7, 8]
    Ts = t_mat(sigma_star, live)
    v = [Fraction(1)] * 6
    for _ in range(200):
        w = apply(Ts, v)
        mx = max(w)
        v = [(x / mx).limit_denominator(10 ** 15) for x in w]
        v = [x if x > 0 else Fraction(1, 10 ** 15) for x in v]
    w = apply(Ts, v)
    lo = min(w[i] / v[i] for i in range(6))
    hi = max(w[i] / v[i] for i in range(6))
    # rho(T) >= rho(T_live) >= lo; and full-matrix upper from before
    Tf = t_mat(sigma_star)
    vf = [Fraction(1)] * 9
    for _ in range(200):
        wf = apply(Tf, vf)
        mx = max(wf)
        vf = [(x / mx).limit_denominator(10 ** 15) for x in wf]
        vf = [x if x > 0 else Fraction(1, 10 ** 15) for x in vf]
    wf = apply(Tf, vf)
    hif = max(wf[i] / vf[i] for i in range(9))
    print(f"[1] rho(T_sigma*) in [{float(lo):.6f}, {float(hif):.6f}] "
          f"(live-block C-W lower, full upper); "
          f"in (0.7620, 0.7622): {Fraction(762,1000) < lo and hif < Fraction(7622,10000)}; "
          f"<= 191/250: {hif <= LAM}")
    ok &= lo > Fraction(7620, 10000) and hif <= LAM

    # LEG 2 (fixed): the tie structure + strict minimality for the rest
    for s in ties:
        Tt = t_mat(s)
        vt = [Fraction(1)] * 9
        for _ in range(200):
            wt = apply(Tt, vt)
            mx = max(wt)
            vt = [(x / mx).limit_denominator(10 ** 15) for x in wt]
            vt = [x if x > 0 else Fraction(1, 10 ** 15) for x in vt]
        wt = apply(Tt, vt)
        hit = max(wt[i] / vt[i] for i in range(9))
        # live block of tied schedule = same live classes
        Tl = t_mat(s, live)
        same = Tl == Ts
        print(f"[2] tie {s}: upper cert {float(hit):.6f} <= 191/250: "
              f"{hit <= LAM}; live block identical to sigma*'s: {same}")
        ok &= hit <= LAM and same
    others = []
    for c0 in lifts(1):
        for c1 in lifts(4):
            for c2 in lifts(7):
                s = {1: c0, 4: c1, 7: c2}
                if s != sigma_star and s not in ties:
                    others.append(s)
    assert len(others) == 24
    n_strict = 0
    for s in others:
        T = t_mat(s)
        certified = False
        for L in (60, 72, 84, 120, 61, 62):
            if trace_pow(T, L) > 9 * LAM ** L:
                certified = True
                break
        if certified:
            n_strict += 1
        else:
            print(f"[2] NOT certified > 191/250: {s}")
    print(f"[2] {n_strict}/24 non-tied schedules certified rho > 191/250")
    ok &= n_strict == 24
    print("ATTACK RESOLVED: tie structure confirmed, all else survives"
          if ok else "UNRESOLVED")
    return 0 if ok else 1

sys.exit(main())
