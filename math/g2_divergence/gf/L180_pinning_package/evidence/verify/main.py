#!/usr/bin/env python3
"""V11 original attack on L180: gap-law + window-closure stress.

Leg 1 (GAP law, exotic systems, larger primes): the filed evidence
checks (GAP) on six systems, p <= 13. Here: systems a in
{3, 5, 7, 9, 11} x k in {-5, -3, -1, 1, 3, 5} x sigma in {0, 1},
long orbit prefixes (2000 steps, bigint), EVERY odd prime
p <= 97 with p not dividing k and p not special (p dividing 2a-1
resp. a-1 -- where the valuation is instead checked to be 0 at
every odd step, the other proved branch). On every consecutive
odd-step pair: the orbit relation exactly, and
min(v_p(b_m), v_p(b_{m'})) <= v_p(2^g - 1). A single violation
refutes Prop W'(ii)'s load-bearing mechanism.

Leg 2 (Prop W, ALL windows): on verified-aperiodic orbits (no
revisit in a 1500-step prefix: 5x+1 from 7 both norms, 7x+1 from
3, 9x+1 from 3, 7x+3 from 5, 11x+1 from 3), EVERY
nonzero window c of width <= 4 with entries in {-2..2} (~624
windows): v_2(b_m) returns to nu infinitely often in-sample --
concretely, the last return happens in the final 10% of the
prefix. A window that locks (v_2 > nu from some point on, on an
orbit with no cycle in range) would contradict Prop W unless the
orbit is secretly eventually periodic.

Leg 3 (special primes at exotic a): p | (2a-1) at sigma = 0 --
p in {13 (a=7), 17 (a=9)...} -- v_p(b_m) = 0 at every odd step.

Exit 1 with a witness on any failure.
"""
import sys
from itertools import product

PRIMES = [p for p in range(3, 98)
          if all(p % q for q in range(2, p))]


def vp(n, p):
    if n == 0:
        return None  # +infinity
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s


def orbit_prefix(n, a, k, sigma, steps):
    out = [n]
    x = n
    for _ in range(steps):
        x = (a * x + k) // (1 << sigma) if x % 2 else x // 2
        out.append(x)
        if x == 0:
            break
    return out


fails = 0
pairs_checked = 0


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


# legs 1 + 3
for a in (3, 5, 7, 9, 11):
    for k in (-5, -3, -1, 1, 3, 5):
        for sigma in (0, 1):
            special = (2 * a - 1) if sigma == 0 else (a - 1)
            for seed in (7, 27, -17, 101):
                orb = orbit_prefix(seed, a, k, sigma, 2000)
                if 0 in orb:
                    continue
                stream = [2 * orb[m + 1] - orb[m]
                          for m in range(len(orb) - 1)]
                odd_steps = [m for m in range(len(stream))
                             if orb[m] % 2]
                # W'(i): stream zero exactly at even steps
                for m in range(len(stream)):
                    if orb[m] % 2:
                        chk(stream[m] % 2 == 1,
                            f'W(i) odd-step stream even: '
                            f'({a},{k},{sigma}) seed {seed} m={m}')
                    else:
                        chk(stream[m] == 0,
                            f'W(i) even-step stream nonzero: '
                            f'({a},{k},{sigma}) seed {seed} m={m}')
                for m, m2 in zip(odd_steps, odd_steps[1:]):
                    g = m2 - m
                    # orbit relation
                    chk((1 << (g - 1 + sigma)) * orb[m2]
                        == a * orb[m] + k,
                        f'orbit relation: ({a},{k},{sigma}) '
                        f'seed {seed} m={m} g={g}')
                    for p in PRIMES:
                        if k % p == 0:
                            continue
                        if special % p == 0:
                            chk(vp(stream[m], p) == 0,
                                f'special prime p={p}: v_p != 0 at '
                                f'odd step: ({a},{k},{sigma}) '
                                f'seed {seed} m={m}')
                            continue
                        s1, s2 = vp(stream[m], p), vp(stream[m2], p)
                        s = min(s1, s2)
                        chk(s <= vp((1 << g) - 1, p) if (1 << g) - 1
                            else True,
                            f'GAP fails: ({a},{k},{sigma}) seed '
                            f'{seed} p={p} m={m} g={g} s={s}')
                    pairs_checked += 1

print(f'legs 1+3: {pairs_checked} consecutive odd pairs checked, '
      f'primes to 97')

# leg 2: all windows on aperiodic-looking orbits
APERIODIC = [(5, 1, 0, 7), (5, 1, 1, 7), (7, 1, 0, 3),
             (9, 1, 1, 3), (7, 3, 0, 5), (11, 1, 1, 3)]
windows = [c for c in product(range(-2, 3), repeat=4)
           if any(c)]
for a, k, sigma, seed in APERIODIC:
    orb = orbit_prefix(seed, a, k, sigma, 1500)
    # confirm no revisit (aperiodic in range)
    chk(len(set(orb)) == len(orb),
        f'orbit ({a},{k},{sigma}) seed {seed} revisits -- '
        'not aperiodic in range')
    H = len(orb) - 4
    for c in windows:
        nu = min(vp(abs(x), 2) for x in c if x)
        last = -1
        for m in range(H):
            b = sum(ci * orb[m + i] for i, ci in enumerate(c))
            if b != 0 and vp(b, 2) == nu:
                last = m
        chk(last >= H * 9 // 10,
            f'window lock suspicion: ({a},{k},{sigma}) seed {seed} '
            f'c={c} last return to nu at {last}/{H}')
print(f'leg 2: {len(windows)} windows x {len(APERIODIC)} aperiodic '
      'orbits: v_2 returns to nu recurrently')

if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('ALL L180 ATTACK LEGS PASS')
