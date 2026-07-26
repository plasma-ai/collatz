#!/usr/bin/env python3
"""V4 independent attack harness for L436 (forced-phase procedure).

My own forced-tree BFS (exact Fractions, no evidence code reused):

A. Re-decide both instances: (1,5) first contradiction at y = 7 with
   v3(25) = 0; (1,7) first at y = 25 with v3(83) = 0.
B. POSITIVE CONTROLS -- the procedure's soundness cuts both ways: on
   compliant systems the forced tree must be contradiction-FREE.
   Menus (1,1) (= genuine T), (5,5), (7,7) (constant unit offsets,
   theta = id after rescale... precisely: theta = id, beta = b) to
   depth 18: any contradiction found would refute L436's soundness
   lemma (or my code). This control is absent from the filed
   evidence.
C. Extra mixed instance (1,11): the mechanism (b3 = 11 = 2 mod 3)
   predicts a d = 0-subtree kill at the first b3-edge; confirm the
   procedure kills it too (consistency of the mechanism prose).

Exit 0 iff no violation found (attack fails to kill).
"""

import sys
from fractions import Fraction


def v3(fr):
    """3-adic valuation of a nonzero Fraction."""
    n, d = fr.numerator, fr.denominator
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    while d % 3 == 0:
        d //= 3
        v -= 1
    return v


def bfs(menu, depth, start_cycle):
    """Forced-phase BFS from the cycle. menu maps r mod 4 -> offset.
    Returns (contradictions list in BFS order, node count)."""
    j_mod = 4

    def t_map(n):
        if n % 2 == 0:
            return n // 2
        return (3 * n + menu[n % j_mod]) // 2

    # verify the seed cycle and pin q on it via the fold
    x0 = start_cycle
    orbit = [x0]
    x = t_map(x0)
    while x != x0:
        orbit.append(x)
        x = t_map(x)
        if len(orbit) > 100:
            raise RuntimeError('no small cycle')
    k = len(orbit)
    a = sum(1 for y in orbit if y % 2 == 1)
    ones = [i for i, y in enumerate(orbit) if y % 2 == 1]
    r_w = sum(3 ** (a - t - 1) * 2 ** ones[t] for t in range(a))
    q0 = Fraction(r_w, 2 ** k - 3 ** a)
    q = {x0: q0}
    # propagate q around the cycle forward (theta(Tx) from theta(x))
    for i in range(k - 1):
        y, z = orbit[i], orbit[i + 1]
        q[z] = q[y] / 2 if y % 2 == 0 else (3 * q[y] + 1) / 2
    contradictions = []
    frontier = list(orbit)
    seen = set(orbit)
    for _ in range(depth):
        nxt = []
        for z in frontier:
            # even preimage 2z, always genuine
            if 2 * z not in seen:
                q[2 * z] = 2 * q[z]
                seen.add(2 * z)
                nxt.append(2 * z)
            # odd preimages: y odd with (3y + menu[y mod 4])/2 = z
            for r in (1, 3):
                b = menu[r]
                if (2 * z - b) % 3 == 0:
                    y = (2 * z - b) // 3
                    if y >= 1 and y % 2 == 1 and y % 4 == r \
                            and y not in seen:
                        numerator = 2 * q[z] - 1
                        if numerator != 0 and v3(numerator) <= 0:
                            contradictions.append((y, z, numerator))
                            seen.add(y)  # do not expand past a kill
                            continue
                        if numerator == 0:
                            q[y] = Fraction(0)
                        else:
                            q[y] = numerator / 3
                        seen.add(y)
                        nxt.append(y)
        frontier = nxt
    return contradictions, len(seen)


def main():
    ok = True

    # A: the two instances
    for menu, kill_y, kill_num in (({1: 1, 3: 5}, 7, 25),
                                   ({1: 1, 3: 7}, 25, 83)):
        contradictions, nodes = bfs(menu, 25, 1)
        if not contradictions:
            print(f'[KILL] menu {menu}: no contradiction found -- '
                  f'certificate refuted')
            ok = False
            continue
        first = contradictions[0]
        if first[0] != kill_y or abs(first[2]) != kill_num:
            print(f'[note] menu {menu}: first contradiction {first} '
                  f'(certificate says y={kill_y}, |num|={kill_num})')
            # not necessarily a kill: BFS order may differ; the
            # certificate only needs SOME bad edge -- check presence
            if not any(c[0] == kill_y and abs(c[2]) == kill_num
                       for c in contradictions):
                print(f'[KILL] menu {menu}: certificate edge absent')
                ok = False
                continue
        print(f'[ok] menu {menu}: killed; first contradiction '
              f'y={first[0]} numerator={first[2]} ({nodes} nodes)')

    # B: positive controls -- compliant systems must be clean
    # ({1:7,3:7} has its small cycle at 5: 5 -> 11 -> 20 -> 10 -> 5)
    for menu, seed in (({1: 1, 3: 1}, 1), ({1: 5, 3: 5}, 1),
                       ({1: 7, 3: 7}, 5)):
        contradictions, nodes = bfs(menu, 18, seed)
        if contradictions:
            print(f'[KILL] positive control {menu}: procedure claims '
                  f'contradiction {contradictions[0]} on a COMPLIANT '
                  f'system -- soundness refuted')
            ok = False
        else:
            print(f'[ok] positive control {menu}: contradiction-free '
                  f'to depth 18 ({nodes} nodes)')

    # C: extra mixed instance (1,11) -- should die
    contradictions, nodes = bfs({1: 1, 3: 11}, 25, 1)
    if contradictions:
        print(f'[ok] menu (1,11): killed as the mechanism predicts '
              f'(first at y={contradictions[0][0]})')
    else:
        print('[note] menu (1,11): NOT killed to depth 25 -- the '
              'mechanism conjecture would need review (no verdict '
              'impact: L436 claims nothing about (1,11))')

    print('ATTACK FAILED TO KILL' if ok else 'ATTACK SUCCEEDED (KILL)')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
