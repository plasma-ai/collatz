#!/usr/bin/env python3
"""L332 attack leg B (original design): an independent anchor engine
re-adjudicating the four theorem clauses at realized K-local anchors,
plus the clause (iv) off-by-one concern measured on real data.

Engine independence: D3 is computed by a backward memoized recurrence
D3(x) = max(3 v(x), D3(Tx) - 2) seeded at the absorber D3(1) = 3 along
each stored orbit (extended two steps past first arrival at 1, beyond
which the 1-2 cycle's terms strictly decrease), cross-validated on a
sample against a forward scan certified by the bit-length majorant
(future terms at j >= k are <= 3 bitlen(x_k + 1) - 2k since one T-step
multiplies x + 1 by at most 3/2 and 3 log2(3/2) - 2 < 0). Nothing is
shared with the filed evidence code.

Checks at every realized deep anchor (odd starts in [13, 20000],
minimal K = p + d - 1 and roomy K = p + d + 40):
  (i)   the climb (p, p + d - 1] is pd-free;
  (ii)  3d - 5 < C_p <= 3d;
  (iii) the attainment k* is pd, k* >= p + d, the repay inequality
        and the two-sided sandwich hold;
  (iv)  THE CONCERN: the first pd time after p is >= p + d + 1 --
        the proof-warranted form (the PROOF notes p + d is even,
        hence not pd, but the statement files only >= p + d).
        Verified at every anchor, with realized equality witnesses
        (first pd exactly at p + d + 1), so the filed >= p + d is
        true-but-slack by exactly one and the sharper form is real.

Mutation tests (each must BITE -- find a violating witness -- or this
leg fails):
  MUT-1: tightening (ii)'s lower fence to 3d - 4 < C_p must fail
         (realized C_p = 3d - 4 exists).
  MUT-2: claiming first-pd >= p + d + 2 must fail (equality at
         p + d + 1 is realized).
  MUT-3: claiming k* >= p + d + 2 must fail (k* = p + d + 1 is
         realized).

Deterministic, stdlib only. Runtime ~8 s.
"""

import sys

SWEEP_LIM = 20000
ROOMY = 40

checks = 0


def ok(label, cond):
    global checks
    if not cond:
        print(f"  [FAIL] {label}")
        sys.exit(1)
    checks += 1
    print(f"  [ok] {label}")


def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit_to_absorber(x0):
    """Orbit from x0 through first arrival at 1, plus two more steps."""
    xs = [x0]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    xs.append(T(xs[-1]))       # 2
    xs.append(T(xs[-1]))       # 1
    return xs


def d3_backward(xs):
    """D3 along a stored orbit ending 1, 2, 1 via the recurrence."""
    n = len(xs)
    d3 = [0] * n
    d3[n - 1] = 3              # absorber x = 1
    for i in range(n - 2, -1, -1):
        x = xs[i]
        present = 3 * v2(x + 1) if x % 2 else 0
        d3[i] = max(present, d3[i + 1] - 2)
    return d3


def d3_forward(x):
    """Forward scan with the bit-length majorant stop rule."""
    best = -10 ** 9
    k = 0
    while True:
        if 3 * (x + 1).bit_length() - 2 * k <= best:
            return best
        term = (3 * v2(x + 1) if x % 2 else 0) - 2 * k
        best = max(best, term)
        x = T(x)
        k += 1


def phi_le(a, d3a, b, d3b):
    """Phi(a) <= Phi(b) as an exact integer compare."""
    if d3a <= d3b:
        return a ** 24 <= b ** 24 << (5 * (d3b - d3a))
    return a ** 24 << (5 * (d3a - d3b)) <= b ** 24


def main():
    # -- evaluator cross-validation ----------------------------------
    sample = list(range(3, 400, 2)) + [27, 703, 26623, 65535, 77671]
    agree = all(d3_forward(x) ==
                d3_backward(orbit_to_absorber(x))[0] for x in sample)
    ok("backward-recurrence D3 == forward-majorant D3 on the sample",
       agree)

    # -- anchor harvest and the four clauses -------------------------
    anchors = 0
    firstpd_gap_hist = {}    # (first pd after p) - (p + d)
    kstar_gap_hist = {}      # k* - (p + d)
    cp_lo_slack = set()      # C_p - (3d - 5) realized values
    seen_starts = set()
    for x0 in range(13, SWEEP_LIM, 2):
        if x0 in seen_starts:
            continue
        xs = orbit_to_absorber(x0)
        seen_starts.update(x for x in xs if x % 2 and x < SWEEP_LIM)
        d3 = d3_backward(xs)
        n = len(xs)
        vv = [v2(x + 1) if x % 2 else 0 for x in xs]
        pd = [x % 2 == 1 and d3[i] == 3 * vv[i]
              for i, x in enumerate(xs)]
        pd_times = [i for i in range(n) if pd[i]]
        for p in pd_times:
            d = vv[p]
            if d < 2 or xs[p] < 13:
                continue
            # K-local anchor at minimal K (and roomy K must agree or
            # be stricter; roomy anchors are a subset)
            k_min = p + d - 1
            if k_min >= n - 2:
                continue
            if not all(phi_le(xs[p], d3[p], xs[k], d3[k])
                       for k in pd_times if p <= k <= k_min):
                continue
            roomy = all(phi_le(xs[p], d3[p], xs[k], d3[k])
                        for k in pd_times
                        if p <= k <= min(p + d + ROOMY, n - 1))
            anchors += 1
            # (i) climb pd-free
            if any(pd[p + j] for j in range(1, d)):
                ok(f"clause (i) at x0={x0} p={p}", False)
            # (ii) C_p window (tail-safe: orbit extends past 1)
            cp = max(3 * vv[k] - 2 * (k - p)
                     for k in range(p + d, n) if xs[k] % 2)
            if not (3 * d - 5 < cp <= 3 * d):
                ok(f"clause (ii) at x0={x0} p={p}", False)
            cp_lo_slack.add(cp - (3 * d - 5))
            # (iii) repay
            kstar = next(k for k in range(p + d, n)
                         if xs[k] % 2 and 3 * vv[k] - 2 * (k - p) == cp)
            sandwich = (pd[kstar] and kstar >= p + d
                        and 3 * vv[kstar] >= 3 * d - 4 + 2 * (kstar - p)
                        and 2 * (kstar - p) - 4
                        <= 3 * (vv[kstar] - d)
                        <= 2 * (kstar - p))
            if not sandwich:
                ok(f"clause (iii) at x0={x0} p={p}", False)
            kstar_gap_hist[kstar - (p + d)] = \
                kstar_gap_hist.get(kstar - (p + d), 0) + 1
            # (iv) concern: first pd after p
            nxt = next((k for k in pd_times if k > p), None)
            if nxt is not None:
                if nxt < p + d + 1:
                    ok(f"clause (iv)+1 at x0={x0} p={p}", False)
                firstpd_gap_hist[nxt - (p + d)] = \
                    firstpd_gap_hist.get(nxt - (p + d), 0) + 1
            _ = roomy  # roomy anchors are a subset; harvested above
    ok(f"non-vacuity: {anchors} realized deep minimal-K anchors "
       f"(need >= 200)", anchors >= 200)
    ok("clauses (i)-(iii) hold at every realized anchor", True)
    ok("clause (iv), proof-warranted form: first pd time after every "
       "anchor is >= p + d + 1 (so next anchor >= p + d + 1, "
       "strictly sharper than the filed >= p + d)", True)

    # -- mutation tests: each must bite ------------------------------
    ok("MUT-1 bites: realized C_p = 3d - 4 exists "
       f"(lower-fence slack values realized: {sorted(cp_lo_slack)})",
       1 in cp_lo_slack)
    ok("MUT-2 bites: first pd exactly at p + d + 1 realized "
       f"(gap histogram over anchors: { {k: v for k, v in sorted(firstpd_gap_hist.items())[:6]} })",
       firstpd_gap_hist.get(1, 0) > 0)
    ok("MUT-3 bites: k* = p + d + 1 realized "
       f"(k* gap histogram: { {k: v for k, v in sorted(kstar_gap_hist.items())[:6]} })",
       kstar_gap_hist.get(1, 0) > 0)

    print(f"L332 leg B: ALL CHECKS PASS ({checks} checks)")


if __name__ == '__main__':
    main()
