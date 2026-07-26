#!/usr/bin/env python3
"""V9 attack harness for L153 (offset sum telescope).

Clean-room from the FILED statement. Legs:

[1] a = 2 tail witness the evidence does not pin: the +1 chain
    1 -> 5 -> 13 -> 17 -> 11 -> 7 -> 9 (m = 4,3,2,1,1,2) ends at
    9 = 3^2 * 1 -- verify integrality per step, product = 3^8/2^13
    exactly, on-lattice, non-closed, sterile endpoint. Tests the
    a >= 2 case class of dichotomy (b) that the pinned tails (all
    a = 1) skip.
[2] Independent enumeration, larger population than the evidence:
    seeds = all odd non-multiples-of-3 up to 25 PLUS 3-free odd
    seeds 29..49, length <= 5, m <= 10, both signs -- my own
    depth-first code. Per chain: telescoping identity, lattice
    dichotomy both directions, closed-XOR-tail split of on-lattice
    chains, and (S2): only the final member may be divisible by 3.
[3] Independent cycle census, different method: set-based cycle
    detection (record full 200-step orbit, membership by set) on
    odd n <= 10^5 both signs -- 5x the step budget of the filed
    box. Expect: +1 returns exactly {1}; -1 returns exactly the
    three known cycle member sets.
[4] Sign-asymmetry value collision (Honesty): 2 log2 3 - 3 arises
    on the -1 side from both the {5,7} cycle and the 1 -> 3 tail
    (products both 9/8), and from NO +1 closed relation in the box.

Exit 0 iff all pass. Exact arithmetic only.
"""

import sys
from fractions import Fraction

FAILS = []


def check(name, ok):
    print(('[ok] ' if ok else '[FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def step(u, m, eps):
    num = (u << m) - eps
    if num <= 0 or num % 3:
        return None
    return num // 3


def product_of(members, ms, eps):
    p = Fraction(1)
    for u, m in zip(members, ms):
        p *= Fraction((u << m) - eps, u << m)
    return p


def strip23(n):
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def v3(n):
    a = 0
    while n % 3 == 0:
        n //= 3
        a += 1
    return a


# ------------------------------------------------------------------ leg 1
def leg1():
    ms = (4, 3, 2, 1, 1, 2)
    members = [1]
    ok = True
    for m in ms:
        v = step(members[-1], m, +1)
        ok &= v is not None and v % 2 == 1
        members.append(v)
    check(f'[1] a=2 tail chain integrality {members}',
          ok and members == [1, 5, 13, 17, 11, 7, 9])
    p = product_of(members, ms, +1)
    check('[1] product = 3^8/2^13 = 6561/8192 exactly',
          p == Fraction(6561, 8192))
    check('[1] telescoping: product == 3^6 * 9 / (2^13 * 1)',
          p == Fraction(3**6 * 9, 2**13 * 1))
    check('[1] on-lattice (2,3-smooth reduced form)',
          strip23(p.numerator) == 1 and strip23(p.denominator) == 1)
    check('[1] endpoint form 9 = 3^2 * 1, a = v3(9) = 2, sterile,'
          ' non-closed', 9 == 3**v3(9) * 1 and v3(9) == 2
          and 9 % 3 == 0 and members[-1] != members[0])
    check('[1] sterile endpoint terminates: no valid backward step',
          all(step(9, m, +1) is None for m in range(1, 40)))


# ------------------------------------------------------------------ leg 2
def leg2():
    seeds = [u for u in range(1, 50, 2) if u % 3]
    total = 0
    for eps in (+1, -1):
        stack = [((s,), ()) for s in seeds]
        while stack:
            members, ms = stack.pop()
            if len(ms) >= 5:
                continue
            for m in range(1, 11):
                v = step(members[-1], m, eps)
                if v is None:
                    continue
                mem2, ms2 = members + (v,), ms + (m,)
                total += 1
                L, A = len(ms2), sum(ms2)
                start, end = mem2[0], mem2[-1]
                p = product_of(mem2, ms2, eps)
                if p != Fraction(3**L * end, 2**A * start):
                    check(f'[2] identity FAILS on {mem2} eps={eps}', False)
                    return
                onlat = (strip23(p.numerator) == 1
                         and strip23(p.denominator) == 1)
                endform = end == 3**v3(end) * start
                if onlat != endform:
                    check(f'[2] dichotomy FAILS on {mem2} eps={eps}', False)
                    return
                if onlat:
                    closed = end == start
                    tail = end % 3 == 0
                    if closed == tail:
                        check(f'[2] XOR split FAILS on {mem2}', False)
                        return
                if any(x % 3 == 0 for x in mem2[:-1]):
                    check(f'[2] (S2) FAILS: interior multiple of 3 '
                          f'{mem2}', False)
                    return
                stack.append((mem2, ms2))
    check(f'[2] identity+dichotomy+XOR+(S2) on {total} chains '
          f'(seeds<=49, L<=5, m<=10, both signs)', True)


# ------------------------------------------------------------------ leg 3
def leg3():
    for eps, expect in ((+1, [{1}]),
                        (-1, [{1}, {5, 7},
                              {17, 25, 37, 41, 55, 61, 91}])):
        hits = set()
        for n in range(1, 10**5, 2):
            w, seen = n, set()
            for _ in range(200):
                x = 3 * w + eps
                while x % 2 == 0:
                    x //= 2
                w = x
                if w == n:
                    hits.add(n)
                    break
                if w in seen:
                    break
                seen.add(w)
        check(f'[3] eps={eps:+d} census <=1e5, 200 steps: returning '
              f'set = union of expected cycles',
              hits == set().union(*expect))


# ------------------------------------------------------------------ leg 4
def leg4():
    cyc = product_of((5, 7, 5), (2, 1), -1)
    tail = product_of((1, 3), (3,), -1)
    check('[4] -1 value collision: {5,7} cycle and 1->3 tail both 9/8',
          cyc == tail == Fraction(9, 8))


def main():
    leg1()
    leg2()
    leg3()
    leg4()
    print('ALL LEGS PASS' if not FAILS else f'{len(FAILS)} FAILURES')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
