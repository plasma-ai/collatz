#!/usr/bin/env python3
"""V3 independent attack harness for L56 (anchored ray family).

Re-implemented from the statement alone. Legs:
A. Depth oracle by RAW forward simulation of C (step-by-step, counting
   odd values until the first power of 2 -- no oddpart/chain shortcut),
   vs BFS generation from trunk anchors, set-exact at depths 1..5 up to
   20001 (one depth beyond the filed evidence).
B. Closed forms (b) probed exactly at anchor boundaries: x = u_j - 1,
   u_j, u_j + 1 for j <= 30 (x up to ~4^30) -- the counts must jump
   exactly at u_j.
C. Leaf recursion (c) pushed to F_4 (parents A_3), plus F_2/F_3, at
   seven x values including boundary-adjacent ones.
D. Word bound (d)(ii) at depths 1..5 and (d)(i) with a tightness
   control (u = 1 nearly achieves the per-node bound).
E. Mirror BFS from mirror anchors (2^(2j+1)+1)/3 with mirror child
   relation: every generated member (depths 1..3, up to 50001) reaches
   1 under Cm by raw simulation; one-in-three leaf law holds on the
   mirror side; and 5 NEVER appears in any mirror level (non-transport
   completeness cross-check).
Exit 0 iff the attack fails to kill.
"""

import sys

FAILS = []


def check(label, ok):
    if not ok:
        FAILS.append(label)
        print(f'  [KILL] {label}')


def is_pow2(n):
    return n >= 1 and n & (n - 1) == 0


def forward_depth(m, cap_steps=10 ** 6):
    """d(m) by raw simulation: count odd values until a power of 2."""
    count = 0
    n = m
    for _ in range(cap_steps):
        if n != 1 and is_pow2(n):
            return count
        if n % 2 == 1:
            count += 1
            n = 3 * n + 1
        else:
            n //= 2
        if n == 1:  # reached 1 without passing a bigger power of 2 first?
            # 1's predecessor is 2, before that 4 = 2^2: the simulation
            # must have returned at 4 already; reaching here means m = 1.
            return count
    raise RuntimeError(f'unresolved orbit for {m}')


def children(u, cap, b=1):
    if u % 3 == 0:
        return []
    if b == 1:
        p = 2 if u % 3 == 1 else 1
        v = (2 ** p * u - 1) // 3
        out = []
        while v <= cap:
            out.append(v)
            v = 4 * v + 1
    else:
        p = 2 if u % 3 == 2 else 1
        v = (2 ** p * u + 1) // 3
        out = []
        while v <= cap:
            out.append(v)
            v = 4 * v - 1
    return out


def bfs_levels(depths, top_cap, b=1):
    """levels[d] = A_d up to caps shrinking (3c+1)/2 per level up."""
    caps = [0] * (depths + 1)
    caps[depths] = top_cap
    for d in range(depths - 1, 0, -1):
        caps[d] = (3 * caps[d + 1] + 1) // 2
    levels = {1: []}
    j = 2 if b == 1 else 1
    while True:
        anchor = (4 ** j - 1) // 3 if b == 1 else (2 ** (2 * j + 1) + 1) // 3
        if anchor > caps[1]:
            break
        levels[1].append(anchor)
        j += 1
    for d in range(2, depths + 1):
        levels[d] = sorted(v for u in levels[d - 1]
                           for v in children(u, caps[d], b))
    return levels, caps


def flog2(n):
    k, p = 0, 2
    while p <= n:
        k += 1
        p *= 2
    return k


def leg_a():
    print('A. raw-forward depth oracle vs BFS, depths 1..5, X = 20001')
    X = 20001
    levels, _ = bfs_levels(5, X)
    forward = {d: set() for d in range(1, 6)}
    for m in range(3, X + 1, 2):
        d = forward_depth(m)
        if d <= 5:
            forward[d].add(m)
    for d in range(1, 6):
        bfs_d = {v for v in levels[d] if v <= X}
        check(f'depth-{d} set equality (|BFS|={len(bfs_d)})',
              bfs_d == forward[d])


def leg_b():
    print('B. closed forms at anchor boundaries j <= 30')
    for j in range(2, 31):
        uj = (4 ** j - 1) // 3
        for x in (uj - 1, uj, uj + 1):
            L = flog2(3 * x + 1)
            expect_a1 = max(0, L // 2 - 1)
            expect_f1 = L // 6
            direct_a1 = sum(1 for jj in range(2, j + 2)
                            if (4 ** jj - 1) // 3 <= x)
            direct_f1 = sum(1 for jj in range(2, j + 2)
                            if jj % 3 == 0 and (4 ** jj - 1) // 3 <= x)
            check(f'#A_1 at x=u_{j}{x - uj:+d}', direct_a1 == expect_a1)
            check(f'#F_1 at x=u_{j}{x - uj:+d}', direct_f1 == expect_f1)


def leaf_sum(units, x):
    total = 0
    for u in units:
        p = 2 if u % 3 == 1 else 1
        v0 = (2 ** p * u - 1) // 3
        e0 = 2 * ((-v0) % 3) + p
        if 2 ** e0 * u <= 3 * x + 1:
            q = (3 * x + 1) // (2 ** e0 * u)
            total += flog2(q) // 6 + 1
    return total


def leg_c():
    print('C. leaf recursion to F_4, seven x values')
    X = 30001
    levels, _ = bfs_levels(4, X)
    xs = [17, 100, X // 9, X // 3, X // 2, X - 2, X]
    for d in (1, 2, 3):
        for x in xs:
            direct = sum(1 for m in levels[d + 1]
                         if m <= x and m % 3 == 0)
            units = [u for u in levels[d]
                     if u % 3 != 0 and u <= (3 * x + 1) // 2]
            check(f'F_{d + 1} identity at x={x}', direct == leaf_sum(units, x))


def leg_d():
    print('D. word bound depths 1..5 + per-node tightness control')
    X = 20001
    levels, _ = bfs_levels(5, X)
    L = flog2(X)
    for d in range(1, 6):
        n_d = sum(1 for v in levels[d] if v <= X)
        check(f'word bound depth {d}: {n_d} <= ((d+L)//2+4)^{d}',
              n_d <= ((d + L) // 2 + 4) ** d)
    for x in (100, 10 ** 4, 10 ** 8):
        bound = flog2(3 * x + 1) // 2 + 1
        worst = max(len(children(u, x)) for u in (1, 5, 7, 11, 25, 85))
        check(f'(d)(i) per-node bound at x={x}', worst <= bound)
        check(f'(d)(i) tightness control at x={x} (u=1 within 2 of bound)',
              len(children(1, x)) >= bound - 2)


def leg_e():
    print('E. mirror BFS soundness + non-transport completeness')

    def cm(n):
        return n // 2 if n % 2 == 0 else 3 * n - 1

    def reaches_1_cm(m, cap=10 ** 5):
        n, seen = m, set()
        while n != 1:
            if n in seen or len(seen) > cap:
                return False
            seen.add(n)
            n = cm(n)
        return True

    X = 50001
    levels, _ = bfs_levels(3, X, b=-1)
    for d in range(1, 4):
        members = [v for v in levels[d] if v <= X]
        check(f'mirror depth-{d} members all reach 1 under Cm '
              f'({len(members)} checked)',
              all(reaches_1_cm(m) for m in members))
        check(f'mirror depth-{d}: 5 never generated (non-transport)',
              5 not in levels[d])
    for u in levels[1][:20]:
        if u % 3 == 0:
            continue
        kids = children(u, 4 ** 10 * u, b=-1)
        flags = [v % 3 == 0 for v in kids]
        check(f'mirror one-in-three law at anchor {u}',
              all(sum(flags[i:i + 3]) == 1 for i in range(len(flags) - 2)))


def main():
    leg_a()
    leg_b()
    leg_c()
    leg_d()
    leg_e()
    if FAILS:
        print(f'REFUTATION CANDIDATES: {len(FAILS)}')
        return 1
    print('ATTACK FAILED TO KILL: all independent recomputations agree.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
