#!/usr/bin/env python3
"""V5 original attacks on L97 (backward tree floor).

A1: ROOT SWEEP -- the theorem claims the floor for EVERY non-periodic
    unit-label root; the filed evidence tests 4 roots. Sweep all
    unit-label off-cycle roots u0 <= 120 for both signs and check
    #{z in Anc(u0), z <= x} >= (1/2)(x/(u0+2))^(1/4) at EVERY integer
    x in [u0+2, M] (exact integers: (2 c)^4 (u0+2) >= x), M = 6000.
    Ancestor sets computed once from forward paths (independent
    method: path sets, not per-root iteration).
A2: DEEPER TREE -- rebuild the derived binary tree to depth 14 (> the
    evidence's 12) for roots 8 (+1) and 50 (-1), all invariants.

Exit 0 iff every attack fails to kill.
"""
import sys

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= ok
    print(f"  [{'ok' if ok else 'KILL'}] {name}")


def t_b(n, eps):
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


TMINUS_CYCLES = frozenset(
    {1} | {5, 7, 10}
    | {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})
T_CYCLE = frozenset({1, 2})

M = 6000
ROOT_MAX = 120

for eps, cycles in ((1, T_CYCLE), (-1, TMINUS_CYCLES)):
    # forward path of every z <= M until it enters a cycle
    paths = {}
    unresolved = 0
    for z in range(1, M + 1):
        n, path = z, []
        for _ in range(10 ** 4):
            path.append(n)
            if n in cycles:
                break
            n = t_b(n, eps)
        else:
            unresolved += 1
        paths[z] = path
    report(f"A1 eps={eps:+d}: all paths resolve", unresolved == 0)

    roots = [u for u in range(1, ROOT_MAX + 1)
             if u % 3 != 0 and u not in cycles]
    kills = []
    for u0 in roots:
        anc = sorted(z for z, p in paths.items() if u0 in p)
        s_t = u0 + 2
        # every integer x in [s_t, M]: floor via running count
        c, i, bad = 0, 0, None
        for x in range(s_t, M + 1):
            while i < len(anc) and anc[i] <= x:
                c, i = c + 1, i + 1
            if (2 * c) ** 4 * s_t < x:
                bad = (x, c)
                break
        if bad:
            kills.append((u0, bad))
    report(f"A1 eps={eps:+d}: floor at ALL x for {len(roots)} roots "
           f"(kills: {kills[:3]})", not kills)

# ---- A2: deeper derived tree, depth 14 ----------------------------
def live_set(eps):
    live = set()
    for a in (1, 2, 4, 8, 7, 5):
        if a % 3 == (2 * eps) % 3:
            rep = (2 * a - eps) % 9
            if rep % 3 == 0 and (rep // 3) % 3 != 0:
                live.add(a)
    return live


for u0, eps in ((8, 1), (50, -1)):
    live = live_set(eps)
    level, seen, ok = [u0], {u0}, True
    for d in range(1, 15):
        nxt = []
        for v in level:
            w, j = v, 0
            while w % 9 not in live and j <= 10:
                w, j = 2 * w, j + 1
            ok &= j <= 3
            e, o = 2 * w, (2 * w - eps) // 3
            ok &= (2 * w - eps) % 3 == 0 and o % 2 == 1
            ok &= t_b(o, eps) == w and t_b(e, eps) == w
            ok &= e % 3 != 0 and o % 3 != 0
            nxt += [e, o]
        ok &= len(set(nxt)) == 2 ** d and not (set(nxt) & seen)
        ok &= max(nxt) + 2 <= 16 ** d * (u0 + 2)
        seen |= set(nxt)
        level = nxt
    report(f"A2 eps={eps:+d}, root {u0}: depth-14 tree, all "
           f"invariants", ok)

print("ATTACKS ALL FAILED TO KILL" if ok_all else "*** KILL FOUND ***")
sys.exit(0 if ok_all else 1)
