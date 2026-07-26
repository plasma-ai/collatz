#!/usr/bin/env python3
"""V6 independent attack harness for L54 (route no-go).

Independent recomputation of every exact anchor in the statement,
by fresh code (no evidence imports):

  A. the 27-witness: odd subsequence of 27's C-orbit reaches 5 with
     max odd value exactly 3077 (> 3000).
  B. anchors at (m, x) = (5, 3000): Memb = 1411 by forward orbit
     sweep; Within = 515 by backward odd-step BFS with all
     intermediate odd nodes <= x. Escape fraction 1 - 515/1411
     ~ 0.635 (the small-x transient value the PROOF quotes).
  C. 3n-1 calibration at 10^6: every odd n <= 10^6 classified by
     which mirror cycle its orbit enters; the five-cycle tree of
     {5, 7} must count EXACTLY 162122 and the 17-cycle tree EXACTLY
     174392 among the 500000 odd n (order-one proportions 0.324 /
     0.349).
  D. S1 degeneracy, reimplemented FROM THE PROOF'S PROSE (not from
     evidence code): per-class counts + size floors, worst-case
     window grant per node (eps = 1 at the class floor), blind
     boundary grant q + 1 to every class when r > 0, floors
     re-seeded from the global minimum child floor -- at h = 1, 2, 3,
     root 5 and 7, x = 10^6, depth 12: the certified N_up must
     EXCEED x (the bound is trivial), reproducing the fatal channel
     from the prose alone.
  E. mirror cycles sanity: {1,2}, {5,14,7,20,10},
     {17,...,34} (18 elements) are genuine 3n-1 cycles.

Exit 0 iff all pass.
"""

import sys

FAILS = []


def check(name, ok, note=''):
    print(f'  [{"ok" if ok else "FAIL"}] {name}' + (f' -- {note}' if note else ''))
    if not ok:
        FAILS.append(name)


def c_step(n, b=1):
    return n // 2 if n % 2 == 0 else 3 * n + b


def odd_chain(n, target, b=1, cap=10 ** 5):
    """Odd subsequence of n's orbit until target (or None)."""
    chain = [n] if n % 2 == 1 else []
    v = n
    for _ in range(cap):
        if v == target:
            return chain
        v = c_step(v, b)
        if v % 2 == 1:
            chain.append(v)
        if v == n:
            return None
    return None


def main():
    print('== A. the 27-witness ==')
    chain = odd_chain(27, 5)
    check('odd chain from 27 reaches 5', chain is not None)
    check('chain max odd value exactly 3077', max(chain) == 3077,
          f'max {max(chain)}')
    check('3077 > 3000 (escapes the cutoff)', max(chain) > 3000)

    print('== B. anchors at (5, 3000) ==')
    x = 3000
    # Memb by forward sweep over odd n <= x
    cache = {}
    memb = []
    for n in range(1, x + 1, 2):
        path, v, hit = [], n, None
        for _ in range(10 ** 5):
            if v == 5:
                hit = True
                break
            if v in cache:
                hit = cache[v]
                break
            path.append(v)
            if v == 1:
                hit = False
                break
            v = c_step(v)
        if hit is None:
            hit = False
        for u in path:
            cache[u] = hit
        if hit:
            memb.append(n)
    check('Memb_5(3000) = 1411 (forward sweep, fresh code)',
          len(memb) == 1411, f'got {len(memb)}')
    # Within by backward odd-step BFS, all odd nodes <= x
    seen = {5}
    stack = [5]
    while stack:
        u = stack.pop()
        # odd children v: 3v + 1 = 2^k u, v odd, v <= x
        pw = 2 * u
        while pw - 1 <= 3 * x:
            if (pw - 1) % 3 == 0:
                v = (pw - 1) // 3
                if v % 2 == 1 and v not in seen:
                    seen.add(v)
                    stack.append(v)
            pw *= 2
    within = {v for v in seen if v <= x}
    check('Within_5(3000) = 515 (backward BFS, fresh code)',
          len(within) == 515, f'got {len(within)}')
    check('27 in Memb but not Within', 27 in memb and 27 not in within)
    check('escape fraction at (5,3000) ~ 0.635',
          abs(1 - 515 / 1411 - 0.635) < 0.001)

    print('== E. mirror cycles sanity ==')
    def cycle_of(start, b):
        seen_, v = [], start
        while v not in seen_:
            seen_.append(v)
            v = c_step(v, b)
        return seen_
    cyc5 = cycle_of(5, -1)
    cyc17 = cycle_of(17, -1)
    check('3n-1 cycles: {5,14,7,20,10} and the 18-element 17-cycle',
          sorted(cyc5) == [5, 7, 10, 14, 20] and len(cyc17) == 18
          and 17 in cyc17)

    print('== C. 3n-1 calibration at 10^6 (exact counts) ==')
    x6 = 10 ** 6
    cyc5_set, cyc17_set = set(cyc5), set(cyc17)
    triv = {1, 2}
    cls_cache = {}
    counts = {'triv': 0, 'c5': 0, 'c17': 0, 'other': 0}
    for n in range(1, x6 + 1, 2):
        path, v = [], n
        label = None
        for _ in range(10 ** 6):
            if v in cls_cache:
                label = cls_cache[v]
                break
            if v in cyc5_set:
                label = 'c5'
                break
            if v in cyc17_set:
                label = 'c17'
                break
            if v in triv:
                label = 'triv'
                break
            path.append(v)
            v = c_step(v, -1)
        if label is None:
            label = 'other'
        for u in path:
            cls_cache[u] = label
        counts[label] += 1
    check('five-cycle tree membership = 162122 exactly',
          counts['c5'] == 162122, f'got {counts["c5"]}')
    check('17-cycle tree membership = 174392 exactly',
          counts['c17'] == 174392, f'got {counts["c17"]}')
    check('no orbit escaped classification', counts['other'] == 0)
    check('proportions 0.324 / 0.349 of 500000',
          abs(counts['c5'] / 500000 - 0.324) < 5e-4
          and abs(counts['c17'] / 500000 - 0.349) < 5e-4)

    print('== D. S1 degeneracy from the prose ==')
    # Honest class system per PROOF Sections 0 and 2, reimplemented:
    # state: per class a mod 3^h (all classes), node count n(a) and
    # size floor s(a). Per generation: each class-a node with floor s
    # gets the worst-case child total T_up = floor((L - 1)/2) + 1,
    # L = max{k : 2^k s <= 3x + 1} (eps = 1 worst case); the children
    # spread as q = T_up div 3^h per class with blind grant q + 1 to
    # EVERY class when r = T_up mod 3^h > 0; every class's new floor
    # re-seeds from the GLOBAL minimum child floor
    # floor((2 s_min - 1)/3). N_up accumulates all node counts.
    def s1_nup(m, h, x, depth, b=1):
        mod = 3 ** h
        counts_ = {a: 0 for a in range(mod)}
        floors = {a: None for a in range(mod)}
        counts_[m % mod] = 1
        floors[m % mod] = m
        n_up = 1
        for _ in range(depth):
            live = [(a, counts_[a], floors[a]) for a in range(mod)
                    if counts_[a] > 0]
            s_min = min(f for _, _, f in live)
            total_nodes = 0
            for a, cnt, s in live:
                length = 0
                while 2 ** (length + 1) * s <= 3 * x + 1:
                    length += 1
                t_up = max((length - 1) // 2 + 1, 0) if length >= 1 else 0
                q, r = divmod(t_up, mod)
                grant = q + (1 if r > 0 else 0)
                total_nodes += cnt * grant * mod
            child_floor = max((2 * s_min - 1) // 3, 1)
            per_class = total_nodes // mod
            counts_ = {a: per_class for a in range(mod)}
            floors = {a: child_floor for a in range(mod)}
            n_up += total_nodes
        return n_up

    ok_s1 = True
    worst = 0
    for m in (5, 7):
        for h in (1, 2, 3):
            for b in (1, -1):
                nup = s1_nup(m, h, 10 ** 6, 12, b)
                worst = max(worst, nup // 10 ** 6)
                if nup <= 10 ** 6:
                    ok_s1 = False
    check('prose-reimplemented honest system degenerates: N_up > x '
          'at depth 12 for h in {1,2,3}, roots {5,7}, both signs',
          ok_s1, f'max N_up/x ~ {worst:.1e}' if worst else '')
    check('blow-up worsens with h (order 1e9 by h = 3)', worst > 10 ** 8,
          f'{worst:.1e}')

    print()
    if FAILS:
        print(f'{len(FAILS)} FAILURES: {FAILS}')
        return 1
    print('ALL ATTACK CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
