#!/usr/bin/env python3
"""V9 attack harness for L107 (word-bound transport).

Clean-room from the FILED statement. Legs:

[1] A genuine k = 2 R1 element model with ADVERSARIAL lift choices,
    a member the filed evidence never touches: X = formal nodes from
    a size-1 anchor; E doubles size, cl -> 2 cl mod 9; O defined
    EXACTLY on cl == 2 eps (mod 3), size law (2s - eps)/3, lift
    chosen adversarially among the three mod-9 lifts (rotating
    choice keyed to the O-count). Both signs. Exhaustive word
    enumeration with SIZE-ONLY pruning (no use of the (a) ceiling
    anywhere -- breaks the filed enumerator's mild circularity).
    Tests: (a) exponent ceiling on every word; (b) both count forms;
    (c) decorated truncation bound.
[2] The R1-entailed sharper ceiling (my own derivation, a
    consistency threat): in ANY R1 model, O is applicable only
    where (2s - eps)/3 >= 1, so each O-step shrinks by a factor
    >= 1/2 (eps = +1, since s >= 2 at applications) or >= 2/3
    (eps = -1). Hence E(w) <= d + lg(x) for eps = +1. If the leg-1
    enumeration ever exceeded this SHARPER ceiling, the size-law
    reading of R1 (codomain Q_{>=1}) would be inconsistent with the
    filed page's restatement. Checked on every enumerated word.
[3] Combinatorial identity spot-check: binom(B+d, d) <= (B+1)^d for
    the full (d, x) grid used, and binom counts weak compositions
    (independent recount by dynamic programming) for B <= 30,
    d <= 6.

Exit 0 iff all pass. Exact arithmetic (Fractions) only.
"""

import sys
from fractions import Fraction
from math import comb

FAILS = []


def check(name, ok):
    print(('[ok] ' if ok else '[FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def lg(x):
    t = 0
    while 2 ** (t + 1) <= x:
        t += 1
    return t


# ------------------------------------------------ the adversarial k=2 model
# A node is (size, cl mod 9, o_count). O-domain: cl % 3 == (2*eps) % 3.
# Lift choice: among {c0, c0+3, c0+6} mod 9 (3*lift == 2*cl - eps mod 9),
# rotate by o_count -- a deterministic "adversary schedule".

def o_domain(cl, eps):
    return cl % 3 == (2 * eps) % 3


def o_step(size, cl, eps, o_count):
    """Adversarial O: size law exact; lift rotated by o_count."""
    new_size = (2 * size - eps) / 3
    base = None
    for c in range(9):
        if (3 * c) % 9 == (2 * cl - eps) % 9 % 9:
            base = c
            break
    # lifts of the mod-3 solution differ by 3 mod 9
    c3 = (2 * cl - eps) % 3  # 3*lift == 2cl - eps needs RHS == 0 mod 3?
    # solve 3*L == (2*cl - eps) (mod 9): solvable iff 3 | (2*cl - eps);
    # R1 guarantees availability implies solvability at the mod-3 level:
    # lifts are L0 + {0, 3, 6} where 3*L0 == (2*cl - eps) mod 9.
    rhs = (2 * cl - eps) % 9
    if rhs % 3 != 0:
        # cl availability should make 2*cl - eps == 0 mod 3
        raise AssertionError('O applied outside its domain')
    l0 = rhs // 3
    lift = (l0 + 3 * (o_count % 3)) % 9
    return new_size, lift


def enumerate_model(eps, d_target, x):
    """All applicable words with |w|_O = d_target ending in O, from the
    size-1 anchor with cl chosen available. SIZE-ONLY pruning."""
    anchor_cl = (2 * eps) % 3  # available at k-level 1; lift to mod 9
    endpoints = []
    max_e = 0
    ceiling_viol = []
    sharp_viol = []
    stack = [(Fraction(1), anchor_cl, 0, 0)]  # size, cl, o_done, e_tot
    while stack:
        s, cl, o_done, e_tot = stack.pop()
        remaining = d_target - o_done
        if remaining == 0:
            continue
        bound = x * 3 ** remaining
        run_s, run_cl, g = s, cl, 0
        while run_s <= bound:
            if o_domain(run_cl, eps) and (2 * run_s - eps) / 3 >= 1:
                v_size, v_cl = o_step(run_s, run_cl, eps, o_done)
                if o_done + 1 == d_target:
                    if v_size <= x:
                        endpoints.append(v_size)
                        e_w = e_tot + g
                        max_e = max(max_e, e_w)
                        if e_w > 2 * d_target + lg(x):
                            ceiling_viol.append((v_size, e_w))
                        sharper = (d_target + lg(x) if eps == 1
                                   else 2 * d_target + lg(x))
                        if e_w > sharper:
                            sharp_viol.append((v_size, e_w))
                else:
                    stack.append((v_size, v_cl, o_done + 1, e_tot + g))
            run_s, run_cl, g = run_s * 2, (2 * run_cl) % 9, g + 1
    return set(endpoints), ceiling_viol, sharp_viol


def leg12():
    x = 2 ** 10
    for eps in (+1, -1):
        all_ok = sharp_ok = counts_ok = True
        skeletons = {}
        for d in range(1, 5):
            eps_endpoints, cviol, sviol = enumerate_model(eps, d, x)
            skeletons[d] = eps_endpoints
            all_ok &= not cviol
            sharp_ok &= not sviol
            b = 2 * d + lg(x)
            counts_ok &= (len(eps_endpoints) <= comb(b + d, d)
                          <= (b + 1) ** d)
        check(f'[1] eps={eps:+d}: (a) ceiling on every word '
              f'(adversarial k=2 model)', all_ok)
        check(f'[1] eps={eps:+d}: (b) both count forms', counts_ok)
        check(f'[2] eps={eps:+d}: sharper R1-entailed ceiling '
              f'(d + lg x for +1)', sharp_ok)
        # (c) decorated truncation
        decorated = {Fraction(1)}
        for d in range(1, 5):
            for v in skeletons[d]:
                ray = v
                while ray <= x:
                    decorated.add(ray)
                    ray *= 2
        cap = (lg(x) + 1) * 5 * (8 + lg(x) + 1) ** 4
        check(f'[1] eps={eps:+d}: (c) decorated count '
              f'{len(decorated)} <= {cap}', len(decorated) <= cap)


def leg3():
    ok = all(comb(b + d, d) <= (b + 1) ** d
             for d in range(1, 7) for b in range(0, 31))
    check('[3] binom(B+d,d) <= (B+1)^d on the grid', ok)
    ok2 = True
    for d in range(1, 7):
        for b in range(0, 31):
            # weak compositions of sum <= b into d parts, by DP
            # (slack variable: sum <= b into d parts == exact sum b
            # into d + 1 parts, i.e. d + 1 prefix-sum rounds)
            dp = [1] + [0] * b
            for _ in range(d + 1):
                acc = 0
                new = []
                for i in range(b + 1):
                    acc += dp[i]
                    new.append(acc)
                dp = new
            ok2 &= dp[b] == comb(b + d, d)
    check('[3] binom counts weak compositions (independent DP)', ok2)


def main():
    leg12()
    leg3()
    print('ALL LEGS PASS' if not FAILS else f'{len(FAILS)} FAILURES')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
