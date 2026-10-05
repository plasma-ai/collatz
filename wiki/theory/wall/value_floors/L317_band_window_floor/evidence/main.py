"""Machine evidence for L317 (band window floor).

Checks, in exact integer arithmetic throughout:

  A  Lemma W2 on word-complete +1 INTO-1 cells (r <= 5, E <= 22;
     quick r <= 4, E <= 16): cap 3^r(v_0+1) <= 2^E + 2^r and
     nonemptiness 2^E >= 2*3^r - 2^r; the minus diagonal violates
     both displays at every r in range.
  B  complete per-width populations by exhaustion over
     v_0 + 1 <= 2^B with a band-exit certificate per root
     (B = 1..5, full; B = 1..4, quick): counts 1, 2, 5, 13, 28 and
     last populated r = 2, 4, 7, 9, 12; on every in-band member the
     floor rho >= bar_3(r) + 2^B bar_3(r-B), the cap v_0+1 <= 2^B,
     the germ cap d <= B, and the finer L316 floor at the member's
     own germ all hold.
  C  sharpness at B = 1: the root chain (word (2,2), E = 4,
     rho = 7) attains the floor exactly.
  D  twin failure: the 3n-1 diagonal (word 1^r, E = r,
     rho = bar_3(r)) is in-band at every width and misses the floor
     by the full premium, B = 1..4, r = B+1..12.
  E  attainment dodge: minimal E with 2^E == bar_3(r) (mod 3^r) is
     exactly r + 3^(r-1), and 2^(r + 3^(r-1)) > 2^B 3^r for every
     1 <= B <= r-1, r = 2..10.

Runtime: --quick ~1 s; default (full) ~1 s. Exit 0 = all pass.
"""

import sys
from itertools import product

from tools import Checker, evidence_parser, v2
from tools.core.maps import syr_step


def bar3(k):
    return 3**k - 2**k


def floor_value(r, b):
    return bar3(r) + 2**b * bar3(r - b)


arguments = evidence_parser('Verify L317, the band window floor.').parse_args()
checker = Checker()

# --- A: Lemma W2 on word-complete cells -------------------------------------
r_cap, e_cap = (4, 16) if arguments.quick else (5, 22)
w2_ok, members = True, 0
for r in range(2, r_cap + 1):
    for e_total in range(r, e_cap + 1):
        for word in product(range(1, e_total - r + 2), repeat=r):
            if sum(word) != e_total:
                continue
            rho, acc = 0, 0
            for e in word:
                rho = 3 * rho + 2**acc
                acc += e
            v0, rem = divmod(2**e_total - rho, 3**r)
            if rem or v0 < 1 or v0 % 2 == 0:
                continue
            # forward-verify membership
            v, ok_word = v0, True
            for e in word:
                v, ext = syr_step(v, b=1)
                if ext != e:
                    ok_word = False
                    break
            if not ok_word or v != 1:
                continue
            members += 1
            if 3**r * (v0 + 1) > 2**e_total + 2**r:
                w2_ok = False
            if 2**e_total < 2 * 3**r - 2**r:
                w2_ok = False
checker.check('A W2 cap + nonemptiness on %d word-complete +1 members'
              % members, w2_ok and members > 0)
if not arguments.quick:
    checker.check('A member count matches the word-complete box (446)',
                  members == 446)

diag_ok = True
for r in range(2, r_cap + 1):
    v, e_total, rho, acc = 1, 0, 0, 0
    for _ in range(r):
        rho = 3 * rho + 2**acc
        v, e = syr_step(v, b=-1)
        acc += e
        e_total += e
    diag_ok = (diag_ok and v == 1 and e_total == r and rho == bar3(r)
               and 3**r * (1 + 1) > 2**r + 2**r
               and 2**r < 2 * 3**r - 2**r)
checker.check('A minus diagonal violates cap AND nonemptiness, r = 2..%d'
              % r_cap, diag_ok)

# --- B: complete populations with band-exit certificates --------------------
b_max = 4 if arguments.quick else 5
expected_counts = {1: 1, 2: 2, 3: 5, 4: 13, 5: 28}
expected_last_r = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12}
r_horizon = 45
pop_ok = True
for b in range(1, b_max + 1):
    count, last_r = 0, 0
    for v0 in range(1, 2**b, 2):  # v_0 + 1 <= 2^B, v_0 odd
        v, e_total, rho, acc, in_band_done = v0, 0, 0, 0, False
        for r in range(1, r_horizon + 1):
            rho = 3 * rho + 2**acc
            v, e = syr_step(v, b=1)
            acc += e
            e_total += e
            if r < b + 1 or v != 1:
                continue
            if 2**e_total <= 2**b * 3**r:
                count += 1
                last_r = max(last_r, r)
                d = v2(v0 + 1)
                if not (rho >= floor_value(r, b) and v0 + 1 <= 2**b
                        and d <= b and rho >= floor_value(r, d)):
                    pop_ok = False
            else:
                # band-exit certificate: past 1 the ratio 4/3 per step
                # makes 2^E > 2^B 3^r permanent once true
                in_band_done = True
                break
        if not in_band_done and 2**e_total <= 2**b * 3**r_horizon:
            pop_ok = False  # horizon too small to certify completeness
    if count != expected_counts[b] or last_r != expected_last_r[b]:
        pop_ok = False
checker.check('B complete populations B = 1..%d: counts %s, last r %s; '
              'floor + caps on every member' % (
                  b_max,
                  [expected_counts[b] for b in range(1, b_max + 1)],
                  [expected_last_r[b] for b in range(1, b_max + 1)]),
              pop_ok)

# --- C: sharpness at B = 1 ---------------------------------------------------
v, e_total, rho, acc = 1, 0, 0, 0
word = []
for _ in range(2):
    rho = 3 * rho + 2**acc
    v, e = syr_step(v, b=1)
    word.append(e)
    acc += e
    e_total += e
checker.check('C sharp at B = 1: root chain word (2,2), E = 4, rho = 7 = floor',
              word == [2, 2] and e_total == 4 and v == 1
              and 2**4 <= 2 * 3**2 and rho == 7 == floor_value(2, 1))

# --- D: twin failure at every eligible (B, r) --------------------------------
twin_ok = True
for b in range(1, 5):
    for r in range(b + 1, 13):
        v, e_total, rho, acc = 1, 0, 0, 0
        for _ in range(r):
            rho = 3 * rho + 2**acc
            v, e = syr_step(v, b=-1)
            acc += e
            e_total += e
        in_band = 2**e_total <= 2**b * 3**r
        full_premium = floor_value(r, b) - rho == 2**b * bar3(r - b)
        twin_ok = (twin_ok and v == 1 and e_total == r and in_band
                   and rho == bar3(r) and full_premium)
checker.check('D minus diagonal in-band below floor by the FULL premium, '
              'B = 1..4, r <= 12', twin_ok)

# --- E: attainment dodge ------------------------------------------------------
dodge_ok = True
for r in range(2, 11):
    m = 3**r
    target = bar3(r) % m
    e_min = next(e for e in range(1, 2 * 3**(r - 1) + r + 1)
                 if pow(2, e, m) == target)
    if e_min != r + 3**(r - 1):
        dodge_ok = False
    for b in range(1, r):
        if 2**e_min <= 2**b * 3**r:
            dodge_ok = False
checker.check('E minimal bar-attaining E = r + 3^(r-1), outside every band, '
              'r = 2..10', dodge_ok)

sys.exit(checker.finish())
