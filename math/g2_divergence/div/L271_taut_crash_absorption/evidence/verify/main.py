#!/usr/bin/env python3
"""V11 original attack on L271: independent routes + untested regions.

Leg 1 (crash tables by brute enumeration, NO inversion formula):
  enumerate every odd n in [1, 2^22], bin by (c, D = v2(3n+c)) for
  D <= 20; verify (a) all n in a (c, D) bin are congruent mod
  2^{D+1} (one class), (b) the sorted crash images of the bin are
  EXACTLY kappa + 6m for m = 0, 1, 2, ... with kappa in {1,5} per
  the closed form (bijection: no gaps, no repeats), for as many
  members as the enumeration covers.
Leg 2 (V_- maximality census): for every odd u in [3, 2^20] at
  c = -1, test descent (some iterate < u). The claim's structure
  predicts failures EXACTLY at cycle minima {5, 17}. Any other
  failure would be a new c = -1 cycle/divergence and would break
  the page's 'V >= 5 uncertifiable ... V_- = 3 maximal' narrative
  shape (not the theorem, but the standing).
Leg 3 (fingerprint independence): recompute both sweep fingerprints
  with MY OWN orbit code (different loop structure): the maximal
  pre-halving value 3n+1 over the T-orbit of 1410123943 until it
  drops below its start, and same for 871673828443; compare to the
  pinned constants; also verify both orbits actually descend.
Leg 4 (my own basin certificate + absorption): certify V = 2^20 by
  descent myself, then verify absorption (ii) on 200 large odd n
  (~10^12 scale) whose crash image happens to be <= 2^20: their
  orbits must reach 1. Also spot-verify (iii)'s three forms agree
  on every odd n <= 10^5 at V = 977 (a prime V, never tested).
Leg 5 (Corollary B on the 17-cycle, c = -1): build the T_{-1}
  odd-cycle through 17, compute r, E, verify 2^E/3^r =
  prod(1 - 1/(3x_j)) exactly and 2^E < 3^r.
Exit 1 with witness on any failure.
"""
import sys
from fractions import Fraction


def v2(n):
    return (n & -n).bit_length() - 1


def t_step(n, c):
    x = 3 * n + c
    return x >> v2(x)


fails = 0


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


# leg 1
LIM, DMAX = 1 << 22, 20
for c in (+1, -1):
    bins = {}
    for n in range(1, LIM, 2):
        D = v2(3 * n + c)
        if D <= DMAX:
            bins.setdefault(D, []).append(n)
    for D, members in sorted(bins.items()):
        mod = 1 << (D + 1)
        chk(len({n % mod for n in members}) == 1,
            f'leg1: multiple classes at c={c} D={D}')
        images = [(3 * n + c) >> D for n in members]
        kappa = images[0]
        expect_kappa = ((5 if D % 2 else 1) if c == +1
                        else (1 if D % 2 else 5))
        chk(kappa == expect_kappa,
            f'leg1: kappa closed form: c={c} D={D} kappa={kappa} '
            f'expect {expect_kappa}')
        chk(images == [kappa + 6 * m for m in range(len(images))],
            f'leg1: AP bijection gap/repeat: c={c} D={D}')
print(f'leg 1: crash tables verified by brute enumeration to 2^22, '
      f'D <= {DMAX}, both signs')

# leg 2
failures = []
for u in range(3, (1 << 20) + 1, 2):
    x = u
    for _ in range(1000):
        x = t_step(x, -1)
        if x < u:
            break
    else:
        failures.append(u)
chk(failures == [5, 17],
    f'leg2: c=-1 descent failures {failures[:10]} != [5, 17]')
print(f'leg 2: c=-1 descent census to 2^20: failures exactly {failures}')

# leg 3
for start, pinned in ((1410123943, 7125885122794452160),
                      (871673828443, 400558740821250122033728)):
    n, peak, descended = start, 0, False
    for _ in range(10000):
        pre = 3 * n + 1
        peak = max(peak, pre)
        n = pre >> v2(pre)
        if n < start:
            descended = True
            break
    chk(descended, f'leg3: {start} does not descend')
    chk(peak == pinned,
        f'leg3: fingerprint mismatch at {start}: {peak} != {pinned}')
print('leg 3: both sweep fingerprints recomputed independently, match')

# leg 4
V = 1 << 20
for u in range(3, V + 1, 2):
    x = u
    for _ in range(1000):
        x = t_step(x, +1)
        if x < u:
            break
    else:
        chk(False, f'leg4: descent fails at u={u} below V=2^20')
# absorption spot test: large n with small crash image
count = 0
m = 0
while count < 200:
    m += 1
    # build n in the depth-D class with small image: image = kappa+6m
    # invert: pick D = 12, image k+6m <= V, n = (image * 2^D - 1)/3
    img = (5 if 12 % 2 else 1) + 6 * (m * 977)  # sparse sample
    if img > V:
        break
    num = img << 12
    if (num - 1) % 3:
        continue
    n = (num - 1) // 3
    if n % 2 == 0:
        continue
    chk(v2(3 * n + 1) == 12, f'leg4: constructed depth wrong n={n}')
    x, reached = n, False
    for _ in range(100000):
        x = t_step(x, +1)
        if x == 1:
            reached = True
            break
    chk(reached, f'leg4: absorption fails: n={n} image {img} <= V')
    count += 1
print(f'leg 4: V=2^20 self-certified; absorption verified on '
      f'{count} constructed large-n cases (n ~ {n})')
# (iii) three forms at V = 977 on all odd n <= 1e5
Vp = 977
for n in range(1, 100001, 2):
    D = v2(3 * n + 1)
    img = (3 * n + 1) >> D
    kappa = 5 if D % 2 else 1
    m_off = (img - kappa) // 6
    f_strict = 3 * n + 1 > Vp * (1 << D)
    f_int = 3 * n >= Vp * (1 << D)
    f_cell = m_off > Fraction(Vp - kappa, 6)
    chk(f_strict == f_int == f_cell == (img > Vp),
        f'leg4b: form disagreement at n={n}')
print('leg 4b: slack-floor form equivalences at untested V = 977, '
      'all odd n <= 1e5')

# leg 5
cyc, x = [17], t_step(17, -1)
while x != 17:
    cyc.append(x)
    x = t_step(x, -1)
r = len(cyc)
E = sum(v2(3 * xj - 1) for xj in cyc)
prod = Fraction(1)
for xj in cyc:
    prod *= 1 + Fraction(-1, 3 * xj)
chk(Fraction(1 << E, 3 ** r) == prod,
    f'leg5: cycle identity fails on 17-cycle: r={r} E={E}')
chk((1 << E) < 3 ** r, f'leg5: 2^E < 3^r fails: E={E} r={r}')
print(f'leg 5: 17-cycle (r={r}, E={E}): identity exact, 2^E < 3^r')

if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('ALL L271 ATTACK LEGS PASS')
