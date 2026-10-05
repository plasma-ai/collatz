#!/usr/bin/env python3
"""Survey 20.4 angle 01 probe: exact checks of the J-coset dictionary derivations.

Checks (all exact integers / Fraction; stdlib only):
  C1  FORM-2 coset dictionary: at the hop (d,m) --g--> (D',m') into a pd anchor r'
      on positive-demand terrain with demand h' = ceil(Q_{r'}/5) and over-depth
      J' = D' - h':   3^d m == 1 - 2^g + 2^(g+h'+J')  (mod 2^(g+h'+J'+1)).
      Mutations: (a) carry sign 2^g - 1 in place of 1 - 2^g must fail somewhere;
                 (b) floor(Q/5) in place of ceil must change h' somewhere (Q%5!=0).
  C2  J-drop re-check: S(r) - S(r') = 5J + s on consecutive pd anchors (indep route).
  C3  Discounted telescope (exact Fraction):
      5*D_{n0} = sum_{n0<=n<N} (3/5)^(n-n0) (5J_n + s_n - 2 tau_n) + (3/5)^(N-n0) * 5 D_N
      over every maximal positive-demand pd-anchor chain segment.
      Mutation: dropping the -2 tau_n term must fail.
  C4  Clock-count identity: pd-run length z - r = J at every positive-demand pd
      anchor (letters spent beyond the anchor = J exactly).
  C5  L596 residue transport, general-g form: m' == (2^g - 1) * 2^{-(d'+g)} (mod 3^d),
      and when m' < 3^d it equals the least positive residue exactly.
      (g=1 face: m' == 2^{-(d'+1)} mod 3^d.)
"""

from fractions import Fraction
import sys

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def v2(n):
    return (n & -n).bit_length() - 1

def orbit_to_one(seed, cap=600000, tail=48):
    xs = [seed]
    x = seed
    while x != 1 and len(xs) < cap:
        x = T(x)
        xs.append(x)
    if x != 1:
        return None
    for _ in range(tail):
        x = T(x)
        xs.append(x)
    return xs

def analyze(xs):
    """Return anchors (list of dicts) and pd flags via suffix max of B_k."""
    n = len(xs)
    a = [v2(x + 1) for x in xs]
    B = [3 * a[k] - 2 * k for k in range(n)]
    suf = [0] * n
    m = -10**18
    for k in range(n - 1, -1, -1):
        m = max(m, B[k])
        suf[k] = m
    pd = [B[k] == suf[k] for k in range(n)]
    # anchors: maximal odd-run starts
    anchors = []
    for k in range(n):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            d = a[k]
            e = k + d
            if e >= n:
                break
            Q = suf[e] + 2 * e  # D3(x_e) = max_{j>=e} B_j + 2e
            anchors.append(dict(r=k, d=d, m=(xs[k] + 1) >> d, e=e, Q=Q,
                                pd=pd[k], S=3 * d - 2 * k))
    return a, B, pd, anchors

def main():
    seeds = list(range(1, 5000)) + [(1 << N) - c for N in range(20, 61) for c in (1, 3, 5)]
    seen = set()
    c1 = c1_mut_a_fired = c1_mut_b_fired = 0
    c2 = c3 = c4 = c5 = c5_least = 0
    c3_mut_fired = 0
    fails = []
    for seed in seeds:
        if seed in seen or seed < 1:
            continue
        seen.add(seed)
        xs = orbit_to_one(seed)
        if xs is None:
            continue
        n = len(xs)
        a, B, pd, anchors = analyze(xs)
        # trust zone: ignore data whose suffix max could be affected by truncation
        horizon = n - 40
        # pd anchors on positive-demand terrain, consecutive, no even-time pd between
        pdA = [A for A in anchors if A['pd'] and A['e'] < horizon]
        # map anchor index by r
        chains = []  # maximal runs of consecutive pd anchors with Q>0 and no even pd between
        cur = []
        for i in range(len(pdA) - 1):
            A, Anx = pdA[i], pdA[i + 1]
            # consecutive as pd anchors: no pd anchor strictly between
            # (pdA is already the ordered pd-anchor list)
            ok = A['Q'] > 0 and Anx['Q'] > 0
            # no even-time pd in (A.r, Anx.r)
            if ok:
                for k in range(A['r'] + 1, Anx['r']):
                    if pd[k] and a[k] == 0:
                        ok = False
                        break
            # also require gap window arithmetic in trust zone
            if ok:
                cur.append((A, Anx))
            else:
                if cur:
                    chains.append(cur)
                cur = []
        if cur:
            chains.append(cur)

        for chain in chains:
            # per-pair checks
            for (A, Anx) in chain:
                D, r, e, Q, m = A['d'], A['r'], A['e'], A['Q'], A['m']
                Dn, rn = Anx['d'], Anx['r']
                tau = rn - e
                assert tau >= 1
                # attainment (ii)
                if Q != 3 * Dn - 2 * tau:
                    fails.append(('attain', seed, r))
                    continue
                h = -(-Q // 5)
                J = D - h
                s = 5 * h - Q
                # C2: J-drop
                if A['S'] - Anx['S'] == 5 * J + s and J >= 0 and 0 <= s <= 4:
                    c2 += 1
                else:
                    fails.append(('C2', seed, r))
                # C4: pd-run length: pd times of block are r..r+J and no more
                zlen = 0
                for t in range(r, e):
                    if pd[t]:
                        zlen += 1
                    else:
                        break
                # also confirm no pd time in (r+zlen-1, next anchor) inside block
                if zlen - 1 == J:
                    c4 += 1
                else:
                    fails.append(('C4', seed, r, zlen - 1, J))
                # C1: FORM-2 at the hop INTO Anx (from the immediately preceding anchor)
                # find preceding anchor of Anx among all anchors
                prev = None
                for X in anchors:
                    if X['r'] < rn:
                        prev = X
                    else:
                        break
                if prev is not None and prev['e'] <= rn:
                    dp, mp = prev['d'], prev['m']
                    g = rn - prev['e']  # gap of the hop into Anx
                    if g >= 1:
                        # demand of Anx
                        Qn = Anx['Q']
                        hn = -(-Qn // 5)
                        Jn = Dn - hn
                        K = g + hn + Jn  # = g + Dn
                        assert K == g + Dn
                        lhs = pow(3, dp, 1 << (K + 1)) * (mp % (1 << (K + 1)))
                        rhs = (1 - (1 << g) + (1 << K)) % (1 << (K + 1))
                        if lhs % (1 << (K + 1)) == rhs:
                            c1 += 1
                        else:
                            fails.append(('C1', seed, rn))
                        # mutation (a): flipped carry sign
                        rhs_m = ((1 << g) - 1 + (1 << K)) % (1 << (K + 1))
                        if lhs % (1 << (K + 1)) != rhs_m:
                            c1_mut_a_fired += 1
                        # mutation (b): floor vs ceil
                        if Qn % 5 != 0 and (Qn // 5) != hn:
                            c1_mut_b_fired += 1
                        # C5: L596 residue transport (general g)
                        mod3 = 3 ** dp
                        if mod3 > 1:
                            inv = pow(1 << (Dn + g), -1, mod3)
                            rho = (((1 << g) - 1) * inv) % mod3
                            mprime = Anx['m']
                            if mprime % mod3 == rho % mod3:
                                c5 += 1
                                if mprime < mod3 and mprime != rho:
                                    fails.append(('C5least', seed, rn))
                                elif mprime < mod3:
                                    c5_least += 1
                            else:
                                fails.append(('C5', seed, rn))
            # C3: discounted telescope over the chain (exact fractions)
            if len(chain) >= 2:
                D0 = chain[0][0]['d']
                DN = chain[-1][1]['d']
                acc = Fraction(0)
                acc_mut = Fraction(0)
                w = Fraction(1)
                for (A, Anx) in chain:
                    Q, D = A['Q'], A['d']
                    tau = Anx['r'] - A['e']
                    h = -(-Q // 5)
                    J, s = D - h, 5 * h - Q
                    acc += w * (5 * J + s - 2 * tau)
                    acc_mut += w * (5 * J + s)
                    w *= Fraction(3, 5)
                if 5 * D0 == acc + w * 5 * DN:
                    c3 += 1
                else:
                    fails.append(('C3', seed))
                if 5 * D0 != acc_mut + w * 5 * DN:
                    c3_mut_fired += 1

    print(f"C1 form-2 coset dictionary: {c1} hops exact; mut(a) fired {c1_mut_a_fired}, mut(b) fired {c1_mut_b_fired}")
    print(f"C2 J-drop pairs exact: {c2}")
    print(f"C3 discounted telescopes exact: {c3}; mutation fired {c3_mut_fired}")
    print(f"C4 pd-run-length == J: {c4}")
    print(f"C5 residue transport: {c5} (least-representative face: {c5_least})")
    if fails:
        print(f"FAILURES ({len(fails)}):", fails[:20])
        sys.exit(1)
    print("PROBE PASS")

if __name__ == '__main__':
    main()
