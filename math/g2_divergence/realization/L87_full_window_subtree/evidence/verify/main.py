#!/usr/bin/env python3
"""V8 original attack on L87 (windowed full-window subtree).

Three legs, all independent of the filed evidence's methods:

A. INDEPENDENT MEMBERSHIP (bottom-up): decide m in OddW_h by walking
   the odd-parent chain (u = (3m+1)/2^v2, t = (k - eps)/2) and
   requiring every step to land in the parent's kept window
   t in [1, 3^h]. Compare against the filed top-down BFS exactly,
   for h = 1 to X = 2e6 and h = 2 to 1e5.

B. BRACKET STRESS (the final claim, untested by the evidence):
   c_lo x^(3/20) <= #(OddW_1 cap [1,x]) <= C_up x^(2/5) for ALL
   x >= 1 -- checked exactly (pure integers) at every count-jump
   point (upper tightest) and every pre-jump point + X (lower
   tightest), X = 2e6.

C. UNTESTED QUANTIFIERS: h = 3 stationary structure (full window
   mod 27, type counts 9/9/9, group marginal closure 3^(h-2) = 3,
   recursion == enumeration) to 1e5; level-2 pairing (three mod-27
   lifts of a fixed class mod 9 carry three DISTINCT level-2 window
   maps) for all odd units u <= 1000.

Exit 0 iff every leg holds (i.e., the attack FAILS to kill).
"""

import sys

C_UP_NUM, C_UP_DEN = 900000000, 13938251  # C_up = num/den
# lower: c_lo = 1/4, theta = 3/20


def eps_of(u):
    return 2 if u % 3 == 1 else 1


def kept_children(u, h):
    e = eps_of(u)
    return [((1 << (e + 2 * t)) * u - 1) // 3
            for t in range(1, 3 ** h + 1)]


def bfs_oddw(h, x):
    members = set()
    stack = [1]
    while stack:
        u = stack.pop()
        if u in members:
            continue
        members.add(u)
        if u % 3 == 0:
            continue
        for v in kept_children(u, h):
            if v <= x:
                stack.append(v)
    return members


def member_bottom_up(m, h, memo):
    """Walk odd-parent chain; every step must be a kept-window hit."""
    if m in memo:
        return memo[m]
    chain = []
    cur = m
    verdict = None
    while True:
        if cur in memo:
            verdict = memo[cur]
            break
        if cur == 1:
            verdict = True
            break
        if cur % 2 == 0:
            verdict = False
            break
        n = 3 * cur + 1
        k = (n & -n).bit_length() - 1
        u = n >> k
        t2 = k - eps_of(u)
        if t2 < 2 or t2 % 2 or t2 // 2 > 3 ** h:
            verdict = False  # t = t2/2 outside [1, 3^h]
            break
        chain.append(cur)
        cur = u
    for c in chain:
        memo[c] = verdict
    memo[m] = verdict
    return verdict


def leg_a():
    ok = True
    for h, x in ((1, 2 * 10 ** 6), (2, 10 ** 5)):
        bfs = bfs_oddw(h, x)
        memo = {}
        walk = {m for m in range(1, x + 1, 2)
                if member_bottom_up(m, h, memo)}
        same = bfs == walk
        print(f"[leg A] h={h} x={x}: bfs={len(bfs)} walk={len(walk)} "
              f"agree={same}")
        ok &= same
    return ok


def leg_b():
    x_max = 2 * 10 ** 6
    members = sorted(bfs_oddw(1, x_max))
    ok = True
    worst_up = None  # (margin ratio proxy, x, count)
    for i, m in enumerate(members):
        cnt = i + 1
        # upper at jump point x = m: cnt^5 * den^5 <= num^5 * m^2
        lhs, rhs = cnt ** 5 * C_UP_DEN ** 5, C_UP_NUM ** 5 * m ** 2
        if lhs > rhs:
            print(f"[leg B] UPPER FAILS at x={m}, count={cnt}")
            ok = False
        if worst_up is None or lhs * worst_up[1] > worst_up[0] * rhs:
            worst_up = (lhs, rhs, m, cnt)
        # lower at pre-jump point x = next-1 (count still cnt):
        x_hi = members[i + 1] - 1 if i + 1 < len(members) else x_max
        # (1/4) x^(3/20) <= cnt  <=>  x^3 <= 4^20 cnt^20
        if x_hi ** 3 > 4 ** 20 * cnt ** 20:
            print(f"[leg B] LOWER FAILS at x={x_hi}, count={cnt}")
            ok = False
    print(f"[leg B] bracket exact at all {len(members)} jump points to "
          f"{x_max}; tightest upper at x={worst_up[2]} "
          f"count={worst_up[3]} (lhs/rhs={worst_up[0]/worst_up[1]:.4f})")
    return ok


def leg_c():
    ok = True
    # h = 3 structure
    x = 10 ** 5
    members = bfs_oddw(3, x)
    units = [u for u in members if u % 3]
    full27 = all(sorted(v % 27 for v in kept_children(u, 3))
                 == list(range(27)) for u in units)
    counts = all(
        [sum(1 for v in kept_children(u, 3) if v % 3 == c)
         for c in (0, 1, 2)] == [9, 9, 9] for u in units)
    def sterile_offset(u, h):
        return next(t % 3 for t, v in
                    enumerate(kept_children(u, h), start=1)
                    if v % 3 == 0)
    closure = True
    for u in units:
        for target in (1, 2):
            group = [v for v in kept_children(u, 3)
                     if v % 3 == target]
            offs = sorted(sterile_offset(v, 3) for v in group)
            closure &= offs == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    total = 1
    for u in units:
        if u > x:
            continue
        e = eps_of(u)
        total += sum(1 for t in range(1, 28)
                     if (1 << (e + 2 * t)) * u <= 3 * x + 1)
    rec = total == len({m for m in members if m <= x})
    print(f"[leg C] h=3 to {x}: full-window-27={full27} "
          f"counts 9/9/9={counts} closure(3x each)={closure} "
          f"recursion=={rec} (|OddW_3|={len(members)})")
    ok &= full27 and counts and closure and rec
    # level-2 pairing: mod-27 lifts carry distinct level-2 maps
    pair = True
    for u in range(1, 1001, 2):
        if u % 3 == 0:
            continue
        maps = {tuple(v % 9 for v in kept_children(u + 9 * j, 1))
                for j in (0, 1, 2)}
        pair &= len(maps) == 3
    print(f"[leg C] level-2 pairing: three mod-27 lifts -> three "
          f"distinct level-2 maps for all odd units <= 1000: {pair}")
    ok &= pair
    return ok


if __name__ == "__main__":
    results = [leg_a(), leg_b(), leg_c()]
    print("ATTACK SURVIVED (claim holds)" if all(results)
          else "ATTACK KILLED SOMETHING")
    sys.exit(0 if all(results) else 1)
