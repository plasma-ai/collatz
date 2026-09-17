#!/usr/bin/env python3
"""Independent second verification route for L147 (adopted verification legs).

Three legs, exact integer arithmetic only, sharing no code with
../main.py:
  1. rotation sweep -- cycle inventories rebuilt from orbit scans (not
     pinned lists) and the side law x0(2^E - q^r) = c*rho with rho > 0
     and E >= r certified at every rotation of every found cycle,
     even starting points included;
  2. by-tops window sweep -- the plus-side window 2^E v_0 > q^r pushed
     past the main suite's boxes (all root partial extractions covered
     via the sigma_0-invariance of 2^E v_0), with the tightness display
     at the q = 3 chain (1, 1);
  3. root-extraction invariance (own design) -- rho computed as a
     word-only oracle is sigma_0-free, so (2^E v_0, rho) is constant on
     every root-extraction class; verified classwise.

Exit 0 = green. --quick trims sweep bounds.
"""
import sys

QUICK = "--quick" in sys.argv
FAILS = []


def check(ok, label):
    print(("  [ok] " if ok else "  [FAIL] ") + label)
    if not ok:
        FAILS.append(label)


def v2(n):
    return (n & -n).bit_length() - 1


def step(q, c, x):
    return q * x + c if x % 2 else x // 2


def orbit_cycle(q, c, seed, cap=10**6, maxsteps=4000):
    # returns the cycle seed falls into (list of values), or None
    seen = {}
    x = seed
    traj = []
    for t in range(maxsteps):
        if x in seen:
            return traj[seen[x]:]
        if x > cap or x < 1:
            return None
        seen[x] = t
        traj.append(x)
        x = step(q, c, x)
    return None


def cycle_data_from(q, c, x0, n):
    # run n forward steps from x0; return (r, E, rho) via the P3 recursion
    x, r, E, rho = x0, 0, 0, 0
    for _ in range(n):
        if x % 2:
            rho = q * rho + 2 ** E
            r += 1
            x = q * x + c
        else:
            E += 1
            x //= 2
    return x, r, E, rho


# --- 1. cycle inventory (found by scan, not hardcoded) + rotation sweep ---
def leg_cycles():
    inventory = {}  # (q, c) -> list of cycles
    scan = 200 if QUICK else 5000
    for (q, c) in [(3, 1), (3, -1), (5, 1), (5, -1), (7, -1)]:
        cycles = []
        seen_cycles = set()
        for seed in range(1, scan + 1):
            cyc = orbit_cycle(q, c, seed)
            if cyc:
                key = frozenset(cyc)
                if key not in seen_cycles:
                    seen_cycles.add(key)
                    cycles.append(cyc)
        inventory[(q, c)] = cycles
    # expected inventories (positive integers)
    check(sorted(min(c) for c in inventory[(3, 1)]) == [1],
          "M(3,+1) scan finds exactly the trivial cycle {1,4,2}")
    m3 = sorted(min(c) for c in inventory[(3, -1)])
    check(m3 == [1, 5, 17], "M(3,-1) scan finds cycles at minima {1,5,17}")
    m5p = sorted(min(c) for c in inventory[(5, 1)])
    check(1 in m5p, "M(5,+1) scan finds the cycle through 1 "
          "(page pins no inventory; side law checked on all found: %s)"
          % m5p)
    check(any(min(c) == 1 and len(c) == 3 for c in inventory[(5, -1)]),
          "M(5,-1) scan finds the cycle (1,4,2)")
    check(inventory[(7, -1)] == [],
          "M(7,-1) scan (seeds <= %d) finds no cycle" % scan)
    # rotation sweep: identity at EVERY rotation of every found cycle
    for (q, c), cycles in inventory.items():
        for cyc in cycles:
            n = len(cyc)
            for x0 in cyc:  # every rotation, even starting points included
                xn, r, E, rho = cycle_data_from(q, c, x0, n)
                ok = (xn == x0 and r >= 1 and E >= r and rho > 0
                      and x0 * (2 ** E - q ** r) == c * rho
                      and (1 if 2 ** E > q ** r else -1) == c)
                if not ok:
                    check(False, "rotation identity fails q=%d c=%d x0=%d"
                          % (q, c, x0))
                    return
    check(True, "side law x0(2^E-q^r)=c*rho, rho>0, E>=r exact at every "
          "rotation of every found cycle (incl. even starts)")
    # pinned witnesses, recomputed
    xn, r, E, rho = cycle_data_from(3, 1, 1, 3)
    check((xn, r, E, rho) == (1, 1, 2, 1) and 1 * (4 - 3) == 1,
          "trivial cycle (1,4,2): 1*(4-3) = +1, rho = 1")
    xn, r, E, rho = cycle_data_from(3, -1, 5, 5)
    check((xn, r, E) == (5, 2, 3) and 5 * (8 - 9) == -rho and rho == 5,
          "M(3,-1) 5-cycle: 5*(8-9) = -5, rho = 5")
    cyc17 = orbit_cycle(3, -1, 17)
    assert cyc17 is not None
    xn, r, E, rho = cycle_data_from(3, -1, 17, len(cyc17))
    check((r, E) == (7, 11) and 17 * (2048 - 2187) == -rho and rho == 2363,
          "M(3,-1) 17-cycle: r=7 E=11, 17*(2048-2187) = -2363, rho = 2363")


# --- 2. by-tops window sweep, c = +1, past the main suite's boxes ---
def leg_window():
    TOP = 2001 if QUICK else 100001
    RMAX = 12 if QUICK else 40
    for q in (3, 5, 7, 9, 17):
        for top in range(1, TOP, 2):  # odd tops v_r
            u, E = top, 0
            for r in range(1, RMAX + 1):
                t = q * u + 1
                s = v2(t)
                u = t >> s
                E += s
                # 2^E v_0 is invariant under root partial extraction
                if not (2 ** E) * u > q ** r:
                    check(False, "window violated q=%d top=%d r=%d" %
                          (q, top, r))
                    return
        # structured extremes: trivial-cycle rider (1,...,1), sigma = 2
        if q == 3:
            for r in (5, 40, 200):
                if not 2 ** (2 * r) * 1 > 3 ** r:
                    check(False, "cycle-rider chain fails at r=%d" % r)
                    return
    check(True, "window 2^E v_0 > q^r on all by-tops chains "
          "(top<%d, r<=%d, q in {3,5,7,9,17}, all root extractions)"
          % (TOP, RMAX))
    check(2 ** 2 * 1 == 3 ** 1 + 1, "tight chain (1,1) at q=3: 2^E v_0 "
          "= 4 = 3+1 (strict > holds, >q^r+1 would fail)")


# --- 3. root-extraction invariance (own design) ---
def oracle_rho(q, word):
    # word = (sigma_0..sigma_{r-1}); rho = sum_j q^{r-1-j} 2^{sigma_{r-j}+..+sigma_{r-1}}
    # (sigma_0-free: the root exponent never enters rho)
    r = len(word)
    rho = 0
    for j in range(r):
        rho += q ** (r - 1 - j) * 2 ** sum(word[r - j:])
    return rho


def chains(q, c, vr_max, r_max):
    # backward chains root-up from deepest odd v_r; middle values forced odd,
    # root parity free (sigma_0 from 0 to full extraction). Yields
    # (values v_0..v_r, word sigma_0..sigma_{r-1}).
    for vr in range(1, vr_max + 1, 2):
        stack = [((vr,), ())]
        while stack:
            vals, word = stack.pop()
            r = len(vals) - 1
            v_next = vals[0]
            t = q * v_next + c
            if t <= 0:
                continue
            e = v2(t)
            if r + 1 <= r_max:
                odd = t >> e
                # middle step: full extraction (odd parent)
                deeper = ((odd,) + vals, (e,) + word)
                if r + 1 < r_max:
                    stack.append(deeper)
                yield deeper
                # root step: partial extraction, any sigma_0 in 0..e
                for s0 in range(e):
                    yield ((t >> s0,) + vals, (s0,) + word)


def leg_root_invariance():
    # 2^E v_0 and rho are both sigma_0-free, so the window margin is
    # invariant under root partial extraction -- group chains by
    # (v_1..v_r, sigma_1..sigma_{r-1}) and demand identical (2^E v_0, rho).
    if QUICK:
        qs, vr_max, r_max = (3, 5, 7), 21, 4
    else:
        qs, vr_max, r_max = (3, 5, 7, 9, 17), 41, 5
    for q in qs:
        groups = {}
        for vals, word in chains(q, +1, vr_max, r_max):
            if len(word) < 1:
                continue
            key = (vals[1:], word[1:])
            item = (2 ** sum(word) * vals[0], oracle_rho(q, word))
            groups.setdefault(key, set()).add(item)
        bad = {k: v for k, v in groups.items() if len(v) != 1}
        if bad:
            k, v = next(iter(bad.items()))
            check(False, "root-extraction NOT invariant q=%d key=%s items=%s"
                  % (q, k, v))
            return
        check(True, "q=%d: %d classes, (2^E v_0, rho) constant on each"
              % (q, len(groups)))


def main():
    leg_cycles()
    leg_window()
    leg_root_invariance()
    if FAILS:
        print("FAILURES: %d" % len(FAILS))
        sys.exit(1)
    print("ALL CHECKS GREEN")
    sys.exit(0)


if __name__ == "__main__":
    main()
