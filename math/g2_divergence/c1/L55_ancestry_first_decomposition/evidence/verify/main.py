#!/usr/bin/env python3
"""V3 independent attack harness for L55 (ancestry first decomposition).

Everything re-implemented from the statement alone (own membership
oracle, own floor-log). Attack legs:
A. EXHAUSTIVE identity sweep: clause (c) verified at EVERY integer
   x in [1, 5000], both maps (the filed evidence samples 5 x values;
   ray-boundary off-by-ones would hide between samples).
B. Ray-boundary probes: x = 2^k m - 1, 2^k m, 2^k m + 1 for every odd
   3-multiple ancestor m <= 99 and k <= 11, x <= 200000, both maps --
   the exact spots where floor(log2(floor(x/m))) jumps.
C. Never-returns concretely: the cousin 5- and 17-cycles contain no
   3-multiple (so basin orbits never return to 0 mod 3); unit closure
   exhaustively to 10^6 both maps.
D. (a) + (e) cross-check on the cousin at range 500000 (beyond the
   filed 200000), my own oracle.
E. (b) criterion vs forward inversion: preimage sets built by
   evaluating the map forward on [1, 2N] and recording hits -- a
   method independent of the (x -+ 1)/3 construction.
Exit 0 iff the attack fails to kill.
"""

import sys

FAILS = []


def check(label, ok):
    if not ok:
        FAILS.append(label)
        print(f'  [KILL] {label}')


def step_plus(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def step_minus(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1


def oddpart(n):
    while n % 2 == 0:
        n //= 2
    return n


def flog2(n):
    k, p = 0, 2
    while p <= n:
        k += 1
        p *= 2
    return k


def build_oracle(step):
    memo = {1: True}

    def member(n):
        path = []
        m = n
        while m not in memo:
            if m in path_set:
                # cycle not through 1
                verdict = False
                break
            path.append(m)
            path_set.add(m)
            m = step(m)
        else:
            verdict = memo[m]
        for p in path:
            memo[p] = verdict
            path_set.discard(p)
        return verdict

    path_set = set()
    return member


def identity_holds(member, x, cap_table):
    # cap_table: sorted list of (n, is_member, odd, div3) precomputed to x
    lhs = sum(1 for n in range(3, x + 1, 3) if member(n))
    rhs = sum(flog2(x // m) + 1
              for m in range(3, x + 1, 6) if member(m))
    return lhs == rhs


def leg_a():
    print('A. exhaustive identity sweep x in [1, 5000], both maps')
    for name, step in (('C', step_plus), ('Cm', step_minus)):
        member = build_oracle(step)
        # warm the memo bottom-up so path recursion stays shallow
        for n in range(1, 5001):
            member(n)
        bad = [x for x in range(1, 5001)
               if not identity_holds(member, x, None)]
        check(f'(c) exhaustive x-sweep [{name}]: first failures {bad[:5]}',
              not bad)


def leg_b():
    print('B. ray-boundary probes x = 2^k m -+ 1, both maps')
    limit = 200000
    for name, step in (('C', step_plus), ('Cm', step_minus)):
        member = build_oracle(step)
        for n in range(1, limit + 1):
            member(n)
        anchors = [m for m in range(3, 100, 6) if member(m)]
        probes = set()
        for m in anchors:
            for k in range(12):
                base = (1 << k) * m
                for x in (base - 1, base, base + 1):
                    if 1 <= x <= limit:
                        probes.add(x)
        bad = [x for x in sorted(probes)
               if not identity_holds(member, x, None)]
        check(f'(c) ray-boundary probes [{name}] ({len(probes)} x values): '
              f'first failures {bad[:5]}', not bad)


def leg_c():
    print('C. cycle 3-multiple scan + unit closure to 10^6')
    for seed in (5, 17):
        cyc, m = [], seed
        while m not in cyc:
            cyc.append(m)
            m = step_minus(m)
        check(f'cousin {seed}-cycle returns to itself and avoids 3Z and 1',
              m == seed and all(v % 3 != 0 for v in cyc) and 1 not in cyc)
    for name, step in (('C', step_plus), ('Cm', step_minus)):
        check(f'unit closure to 10^6 [{name}]',
              all(step(u) % 3 != 0
                  for u in range(1, 10 ** 6 + 1) if u % 3 != 0))


def leg_d():
    print('D. (a)+(e) cross-check on the cousin at 500000')
    member = build_oracle(step_minus)
    limit = 500000
    for n in range(1, limit + 1):
        member(n)
    ok_a = all(member(n) == member(oddpart(n))
               for n in range(1, limit + 1))
    check('(a) membership = membership of odd part [Cm, 5*10^5]', ok_a)
    ok_e = all(member(n) == member(3 * oddpart(n) - 1)
               for n in range(3, limit + 1, 3))
    check('(e) 3-multiple membership = landing-unit membership '
          '[Cm, 5*10^5]', ok_e)
    nonmembers = sum(1 for n in range(1, limit + 1) if not member(n))
    check('mixedness control: nonmembers exist at 5*10^5', nonmembers > 0)
    print(f'   ({nonmembers} cousin nonmembers <= {limit})')


def leg_e():
    print('E. (b) criterion vs forward inversion')
    n_cap = 60000
    for name, step, cls in (('C', step_plus, 4), ('Cm', step_minus, 2)):
        odd_preimages = {}
        for y in range(1, 4 * n_cap, 2):  # odd y; step(y) <= 12n_cap+1
            x = step(y)
            if x <= n_cap:
                odd_preimages.setdefault(x, []).append(y)
        ok = True
        for x in range(1, n_cap + 1):
            has = x in odd_preimages
            ok &= has == (x % 6 == cls)
            if has:
                ok &= len(odd_preimages[x]) == 1  # uniqueness of odd preimage
        check(f'(b) forward-inversion criterion == {cls} (mod 6) [{name}], '
              f'odd preimage unique', ok)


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
