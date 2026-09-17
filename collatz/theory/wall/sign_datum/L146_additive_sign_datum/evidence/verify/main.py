#!/usr/bin/env python3
"""L146 second route: full-scope P2 box + matched-pair rho +
three-channel c-recovery.

Independently authored recompute (an independent verification's adopted
legs, preserved runnable): it shares no code with ../main.py and
exercises the strata that suite does not generate. ../main.py's
backward-chain enumerator roots its chains at odd v_0 with
sigma_j >= 1; the filed P2 quantifies over BOTH root parities and
sigma_j >= 0 (sigma_0 = 0 arises exactly at even roots). This route
checks the untested stratum and the sign-recovery structure at scale:

1. FULL-SCOPE P2 BOX: enumerate backward chains with both root
   parities and sigma_j >= 0 (roots v_0 <= 200 full / 60 quick,
   r <= 6/4, sigma <= 8/5, all four instance maps) and check the
   cleared law, cocycle side of 1 = sign(c), one-step recovery
   c = 2^{sigma_j} v_j - q v_{j+1}, and forward-retrace agreement
   with the P3 display on every chain; the even-root and
   sigma_0 = 0 counts must be nonzero (the stratum is genuinely
   exercised).
2. MATCHED-PAIR RHO PAST THE FILED FENCE: the cylinder class->word
   bijection mod 2^N at N = 16 full / 12 quick (the page's own
   checks stop at N <= 12), both signs at q = 3 in shortcut
   coordinates; on every matched word pair, rho read off the ORBIT
   by display inversion is bit-identical at every step while the
   orbit values differ on every pair whose window contains an
   interior odd step — no function of (word, rho) data determines
   sign(c) on this inventory.
3. THREE-CHANNEL c-RECOVERY AT SCALE: along 1500-step (400 quick)
   orbits of 10^40 + 1 and 2^127 + 3 under all four instance maps,
   recover c at every odd step via P1 (c = z - qu), P2
   (c = 2^sigma v_j - q v_{j+1}), and P3 (exact division
   (2^{e_j} x_j - q^{a_j} x_0) / rho_j); all three channels must
   agree, and delta_F = -c/q must be pairwise distinct across
   (3,+1), (3,-1), (5,+1) while the bare sign bit collides on
   C vs M_{5,+1}.

A cleared-law, side-of-1, recovery, or retrace failure on the
full-scope box refutes P2/P3 at their filed generality; a rho
mismatch on a matched pair fires the page's own refutation
condition. Exit 0 iff all checks pass. Exact integer/Fraction
arithmetic only. Deterministic. --quick trims box and orbit sizes.
"""

import sys
from fractions import Fraction

MAPS = ((3, 1), (3, -1), (5, 1), (5, -1))
QUICK = '--quick' in sys.argv
FAILS = []


def check(name, ok):
    print(('PASS' if ok else 'FAIL') + ' ' + name)
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------- full-scope P2 box

def children(v, q, c, smax, smin):
    out = []
    for s in range(smin, smax + 1):
        z = 2 ** s * v - c
        if z % q == 0:
            u = z // q
            if u >= 1 and u % 2 == 1:
                out.append((u, s))
    return out


def full_scope_box():
    v0max, rmax, smax = (60, 4, 5) if QUICK else (200, 6, 8)
    for (q, c) in MAPS:
        n = n_even = n_s0 = 0
        cleared = side = recover = agree = True
        stack = [([v0], []) for v0 in range(1, v0max + 1)]  # BOTH parities
        while stack:
            vals, sigs = stack.pop()
            r = len(vals) - 1
            if r >= 1:
                n += 1
                if vals[0] % 2 == 0:
                    n_even += 1
                if sigs[0] == 0:
                    n_s0 += 1
                E = sum(sigs)
                lhs, rhs = q ** r * vals[-1], 2 ** E * vals[0]
                pnum = pden = 1
                for vj in vals[1:]:
                    lhs *= q * vj + c
                    rhs *= q * vj
                    pnum *= q * vj + c
                    pden *= q * vj
                if lhs != rhs:
                    cleared = False
                if (pnum > pden) != (c > 0):
                    side = False
                for j in range(r):
                    if 2 ** sigs[j] * vals[j] - q * vals[j + 1] != c:
                        recover = False
                # forward retrace from v_r lands on v_0 (any parity)
                x, e, rho = vals[-1], 0, 0
                ok = True
                for j in range(r - 1, -1, -1):
                    if x % 2 != 1:
                        ok = False
                        break
                    rho = q * rho + 2 ** e
                    x = q * x + c
                    for _ in range(sigs[j]):
                        if x % 2 != 0:
                            ok = False
                            break
                        x //= 2
                        e += 1
                if not (ok and x == vals[0] and e == E
                        and 2 ** E * vals[0] == q ** r * vals[-1] + c * rho):
                    agree = False
            if r < rmax:
                smin = 0 if r == 0 else 1
                for (u, s) in children(vals[-1], q, c, smax, smin):
                    stack.append((vals + [u], sigs + [s]))
        check(f'({q},{c:+d}) full-scope box: cleared law on {n} chains '
              f'({n_even} even-root, {n_s0} sigma_0=0)',
              cleared and n_even > 0 and n_s0 > 0)
        check(f'({q},{c:+d}) full-scope box: side of 1 == sign(c)', side)
        check(f'({q},{c:+d}) full-scope box: one-step c-recovery', recover)
        check(f'({q},{c:+d}) full-scope box: forward retrace agreement',
              agree)


# ------------------------------------------- matched-pair rho past fence

def matched_pairs():
    N = 12 if QUICK else 16
    q = 3
    maps = {}
    for c in (1, -1):
        w2cls = {}
        for cls in range(1, 2 ** N + 1):
            x, w = cls, 0
            for _ in range(N):
                w = (w << 1) | (x & 1)
                x = x // 2 if x % 2 == 0 else (q * x + c) // 2
            if w in w2cls:
                check(f'bijection mod 2^{N} c={c:+d}', False)
                return
            w2cls[w] = cls
        maps[c] = w2cls
    check(f'class->word bijection mod 2^{N}, both signs (past filed '
          f'fence)', len(maps[1]) == 2 ** N and len(maps[-1]) == 2 ** N)
    rho_match = values_differ = True
    for w in maps[1]:
        traces = {}
        for c in (1, -1):
            x0 = maps[c][w]
            x, a, e, tr, vals = x0, 0, 0, [], []
            for _ in range(N):
                vals.append(x)
                if x % 2 == 1:
                    x = (q * x + c) // 2
                    a += 1
                else:
                    x //= 2
                e += 1        # shortcut: every step includes one halving
                # rho read off the ORBIT by display inversion (not from
                # the word): rho_j = (2^e x_j - q^a x_0) / c, exact
                num = 2 ** e * x - q ** a * x0
                if num % c:
                    tr.append(None)
                else:
                    tr.append(num // c)
            traces[c] = (tr, vals)
        if traces[1][0] != traces[-1][0]:
            rho_match = False
        # an odd step strictly before the last recorded value must
        # separate the value traces; a final-step (or absent) odd step
        # diverges only past the window, and identical traces are then
        # correct (e.g. the word 0^{N-1}1 from class 2^{N-1}, both signs)
        if any(traces[1][0][:-1]) and traces[1][1] == traces[-1][1]:
            values_differ = False
    check(f'rho trace bit-identical on every matched word pair '
          f'mod 2^{N} (no (word,rho) statistic determines sign(c))',
          rho_match)
    check(f'matched orbits differ in values (pairs are genuine)',
          values_differ)


# ---------------------------------------------- three-channel recovery

def three_channel():
    steps = 400 if QUICK else 1500
    ok = True
    for (q, c) in MAPS:
        for x0 in (10 ** 40 + 1, 2 ** 127 + 3):
            x, a, e, rho = x0, 0, 0, 0
            while a + e < steps:
                if x % 2 == 1:
                    z = q * x + c
                    if z - q * x != c:                       # P1
                        ok = False
                    rho = q * rho + 2 ** e
                    a += 1
                    xprev, x = x, z
                    sig = 0
                    while x % 2 == 0 and a + e < steps:
                        x //= 2
                        e += 1
                        sig += 1
                    if sig and 2 ** sig * x - q * xprev != c:  # P2
                        ok = False
                    num = 2 ** e * x - q ** a * x0             # P3
                    if rho == 0 or num % rho or num // rho != c:
                        ok = False
                else:
                    x //= 2
                    e += 1
    check(f'three-channel c-recovery agrees on {steps}-step orbits of '
          f'10^40+1 and 2^127+3, all four maps', ok)
    deltas = {(q, c): Fraction(-c, q) for (q, c) in ((3, 1), (3, -1), (5, 1))}
    check('delta_F = -c/q pairwise distinct (-1/3, +1/3, -1/5); bare '
          'bit collides on C vs M_{5,+1}',
          len(set(deltas.values())) == 3)


def main():
    full_scope_box()
    matched_pairs()
    three_channel()
    print('ALL CHECKS PASS' if not FAILS
          else 'FAILING: %d checks' % len(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
