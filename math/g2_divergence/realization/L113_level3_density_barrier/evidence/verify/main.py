#!/usr/bin/env python3
"""V8 original attack on L113 (level-3 density barrier).

Independent legs:

1. FULL INDEPENDENT SWEEP, both signs, my own implementation
   (float pre-pass for ordering + exact Fraction certification of
   every schedule): verify the exact minimum 59113/68513 per sign,
   the pinned winners, and -- the L89 lesson -- enumerate ALL
   schedules whose exact certificate EQUALS the minimum (tie
   census at the certified-value level).
2. MIRROR: the +1 winner set corresponds to the -1 winner set under
   sigma_+(a) = -sigma_-(-a) mod 27.
3. CAP + FLOOR independent: recompute C0 from my own converged
   vector for sigma*_3(-1); verify ceiling arithmetic
   (c = 350478 works, 350477 fails) with the COMMITTED C0 =
   9623772/1463; verify my own vector also certifies 863/1000.
4. DEFICIT DOUBLING independent: exact path simulation on the +1
   unfolding (root 10059, class 2): deficit after O,E^m is
   (1/3) 2^m; verify m = 2 gives 4/3 and m = 10 gives 1024/3; and
   the -1 side has NO positive deficit anywhere on a depth sweep
   (shifts help, sizes >= c beta).
5. LEMMA P INSTANCE: the projected schedule pi(sigma*_3(-1)) mod 9
   satisfies the level-2 lift condition at every available class
   (3 pi(sigma(a)) == 2 pi(a) + 1 mod 9), i.e. the projection of
   the level-3 witness is legal level-2 transition data.
6. PURE-ODD: the odd-edge digraph of sigma*_3(-1) is acyclic;
   longest chain = 3 (as PROOF states).

Exit 0 iff the attack fails to kill.
"""

import sys
from fractions import Fraction
from itertools import product
from math import gcd

M = 27
RAW_MIN = Fraction(59113, 68513)
LAM = Fraction(863, 1000)
SIGMA_M1 = {1: 19, 4: 3, 7: 23, 10: 16, 13: 0, 16: 2, 19: 13, 22: 24, 25: 8}
SIGMA_P1 = {2: 19, 5: 3, 8: 14, 11: 25, 14: 0, 17: 11, 20: 4, 23: 24, 26: 8}


def available(eps):
    return [a for a in range(M) if a % 3 == (2 * eps) % 3]


def lifts(a, eps):
    c = (2 * a - eps) % M
    assert c % 3 == 0
    b0 = (c // 3) % 9  # determined mod-9 value
    return [b0, b0 + 9, b0 + 18]


def cert(sigma, rounds=24):
    """Exact certified upper bound via integer power iteration (my
    own code path: different round count handling, no floats)."""
    v = [1] * M
    for _ in range(rounds):
        w = [0] * M
        for a in range(M):
            w[(2 * a) % M] += v[a]
            if a in sigma:
                w[sigma[a]] += 3 * v[a]
        g = 0
        for x in w:
            g = gcd(g, x)
        v = [x // max(g, 1) for x in w]
    # lam_bar = max_i (T v)_i / v_i with T = (E/2 + 3O/2)
    w = [Fraction(0)] * M
    for a in range(M):
        w[(2 * a) % M] += Fraction(1, 2) * v[a]
        if a in sigma:
            w[sigma[a]] += Fraction(3, 2) * v[a]
    return max(w[i] / Fraction(v[i]) for i in range(M)), v


def main():
    ok = True
    winners = {}
    for eps in (+1, -1):
        av = available(eps)
        lift_sets = [lifts(a, eps) for a in av]
        best, best_sigma, tie_count, ties = None, None, 0, []
        for combo in product(*lift_sets):
            sigma = dict(zip(av, combo))
            lam, _v = cert(sigma)
            if best is None or lam < best:
                best, best_sigma, tie_count, ties = lam, sigma, 1, [sigma]
            elif lam == best:
                tie_count += 1
                ties.append(sigma)
        pinned = SIGMA_M1 if eps == -1 else SIGMA_P1
        print(f"[1] eps={eps:+d}: min = {best} (want {RAW_MIN}: "
              f"{best == RAW_MIN}); winner == pinned: "
              f"{best_sigma == pinned}; TIES AT MIN: {tie_count}")
        if tie_count > 1:
            for t in ties:
                print(f"    tie: {t}")
        ok &= best == RAW_MIN and best_sigma == pinned
        winners[eps] = ties

    # leg 2: mirror on the winner sets
    mirrored = [{(M - a) % M: (M - b) % M for a, b in s.items()}
                for s in winners[-1]]
    mset = {tuple(sorted(d.items())) for d in mirrored}
    pset = {tuple(sorted(d.items())) for d in winners[+1]}
    print(f"[2] mirror: N(winner set(-1)) == winner set(+1): "
          f"{mset == pset}")
    ok &= mset == pset

    # leg 3: cap arithmetic
    lam_w, v = cert(SIGMA_M1)
    vf = [Fraction(x) for x in v]
    w = [Fraction(0)] * M
    for a in range(M):
        w[(2 * a) % M] += Fraction(1, 2) * vf[a]
        if a in SIGMA_M1:
            w[SIGMA_M1[a]] += Fraction(3, 2) * vf[a]
    entrywise = all(w[i] <= LAM * vf[i] for i in range(M))
    c0_mine = sum(vf) / vf[1]
    c0_committed = Fraction(9623772, 1463)
    cap_c = c0_committed / (1 - LAM) ** 2
    print(f"[3] my vector certifies 863/1000 entrywise: {entrywise}; "
          f"my C0 = {c0_mine} (committed {c0_committed}, equal: "
          f"{c0_mine == c0_committed}); ceiling: 350478 >= cap "
          f"{350478 >= cap_c}, 350477 fails {not (350477 >= cap_c)}; "
          f"floor c/C0 = {float(350478 / c0_committed):.3f} > 1: "
          f"{350478 / c0_committed > 1}")
    ok &= entrywise and 350478 >= cap_c and not (350477 >= cap_c)

    # leg 4: deficit simulation
    c = Fraction(10059)
    def deficit_after(m):
        s = (2 * c - 1) / 3          # O
        beta = Fraction(2, 3)
        for _ in range(m):           # E^m
            s, beta = 2 * s, 2 * beta
        return c * beta - s
    d2, d10 = deficit_after(2), deficit_after(10)
    print(f"[4] +1 deficits: O,E^2 = {d2} (want 4/3); O,E^10 = {d10} "
          f"(want 1024/3)")
    ok &= d2 == Fraction(4, 3) and d10 == Fraction(1024, 3)
    # -1 side: no positive deficit on all depth-<=14 paths
    cm = Fraction(350478)
    neg_ok = True
    stack = [(1, cm, Fraction(1))]  # (class, size, beta)
    seen = 0
    while stack and seen < 100000:
        a, s, beta = stack.pop()
        seen += 1
        if s < cm * beta:
            neg_ok = False
            break
        if beta < Fraction(1, 2 ** 14):
            continue
        if beta * 2 <= 2 ** 5:
            stack.append(((2 * a) % M, 2 * s, 2 * beta))
        if a in SIGMA_M1:
            stack.append((SIGMA_M1[a], (2 * s + 1) / 3,
                          beta * Fraction(2, 3)))
    print(f"[4] -1 unfolding: size >= c*beta on {seen} sampled nodes: "
          f"{neg_ok}")
    ok &= neg_ok

    # leg 5: Lemma P instance on sigma*_3(-1)
    proj_ok = True
    for a, b in SIGMA_M1.items():
        proj_ok &= (3 * (b % 9) - (2 * (a % 9) + 1)) % 9 == 0
    print(f"[5] pi(sigma*_3(-1)) satisfies level-2 lift condition: "
          f"{proj_ok}")
    ok &= proj_ok

    # leg 6: odd digraph acyclic, longest chain
    def longest_chain(a, depth=0):
        if a not in SIGMA_M1:
            return depth
        assert depth <= 9, "cycle!"
        return longest_chain(SIGMA_M1[a], depth + 1)
    lc = max(longest_chain(a) for a in SIGMA_M1)
    print(f"[6] longest pure-odd chain under sigma*_3(-1): {lc} "
          f"(PROOF says 3)")
    ok &= lc == 3

    print("ATTACK SURVIVED (claim holds)" if ok
          else "ATTACK KILLED SOMETHING")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
