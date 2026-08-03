#!/usr/bin/env python3
"""RESOLVE 133.1 third implementation (fresh code, exact integers, stdlib).

Independently re-derives, from the statements in NEW_WORK.md alone:
  T1  N1 universal crossing-collision law on fresh random trajectories
      (own RNG, own harness: gcd(u_nu,u_mu) divides odd part of
      N(U) = S(U) + 2^n - 3^f for every crossing pair).
  T2  N6 parity criterion: 3 | N(U) iff trailing zero count of the block
      is even; and 3 | gcd only under that parity.
  T3  N3 run-length identity: sum of s_nu = K over maximal one-runs.
  T4  v_3(L_r) on actual trajectories: is L_r 3-free (CONVERGE N8's
      sentence), or is the truth v_3(L_r) = max_nu (b_nu - f_nu)^+ > 0
      whenever 3 | u_0 (this seat's correction)?
  T5  lcm-waste measurement, own design: waste/r vs log2 r - 2.5 on
      (a) random odd 30-bit conductors, (b) actual crossing conductors
      with 3-part removed, r in {10, 100, 1000, 10000}.
  T6  corner pricing arithmetic recomputed exactly: log2 t_0, run-count
      bound r <= H (not K/2), crossover, lambda threshold.

Bounded up front: trajectory harvesting stops after MAX_STEPS per start
and HARD_CAP total crossings; every loop has a printed row count.
"""
import math, random, sys
from math import gcd

FAILS = []

def check(name, ok, detail=""):
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)

def v2(n):
    return (n & -n).bit_length() - 1

def v3(n):
    b = 0
    while n % 3 == 0:
        n //= 3
        b += 1
    return b

def odd_part(n):
    return n >> v2(n)

def shortcut_word(x0, steps):
    """Shortcut trajectory: letter 1 = (3x+1)/2 at odd x, 0 = x/2 at even.
    Returns (word, endpoints) with endpoints[i] = value before letter i."""
    w, xs, x = [], [], x0
    for _ in range(steps):
        xs.append(x)
        if x % 2 == 1:
            w.append(1)
            x = (3 * x + 1) // 2
        else:
            w.append(0)
            x = x // 2
        if x == 1:
            xs.append(x)
            break
    return w, xs

def S_of(word):
    """S(U) = sum 3^{f-j} 2^{q_j} over one-positions q_1<...<q_f."""
    ones = [q for q, c in enumerate(word) if c == 1]
    f = len(ones)
    return sum(3 ** (f - j) * 2 ** q for j, q in enumerate(ones, start=1)), f

def crossings(word, xs):
    """Run-start crossings: indices n with x_n odd that begin a maximal
    one-run. Returns list of (n, f_n, x_n, s_n, u_n)."""
    out, f = [], 0
    for n, c in enumerate(word):
        if n >= len(xs):
            break
        x = xs[n]
        if c == 1 and (n == 0 or word[n - 1] == 0):
            s = v2(x + 1)
            u = (x + 1) >> s
            out.append((n, f, x, s, u))
        if c == 1:
            f += 1
    return out

# ---------- T1 / T2 / T3 ----------
rng = random.Random(0xA7C0DE)
N_STARTS, MAX_STEPS, PAIR_CAP = 120, 500, 250_000
pairs = shared = n6_pairs = n6_both3 = 0
largest_shared = 0
t3_ok = True
for t in range(N_STARTS):
    x0 = rng.randrange(3, 1 << 62) | 1
    w, xs = shortcut_word(x0, MAX_STEPS)
    cr = crossings(w, xs)
    K = sum(w)
    # T3: sum of run lengths = number of ones
    if sum(c[3] for c in cr) != K:
        t3_ok = False
    for i in range(len(cr)):
        for j in range(i + 1, len(cr)):
            if pairs >= PAIR_CAP:
                break
            n_i, f_i, x_i, s_i, u_i = cr[i]
            n_j, f_j, x_j, s_j, u_j = cr[j]
            U = w[n_i:n_j]
            SU, f = S_of(U)
            n = len(U)
            NU = SU + 2 ** n - 3 ** f
            g = gcd(u_i, u_j)
            if g > 1:
                shared += 1
                largest_shared = max(largest_shared, g)
                if odd_part(NU) % g != 0:
                    check("T1_N1_universal_collision", False,
                          f"x0={x0} pair=({n_i},{n_j}) g={g}")
                    sys.exit(1)
            # T2: parity criterion (block has trailing zeros iff word[n_j-1]==0;
            # run-start guarantees it). z_last = trailing zero count of U.
            z_last = 0
            for c in reversed(U):
                if c == 0:
                    z_last += 1
                else:
                    break
            n6_pairs += 1
            if (NU % 3 == 0) != (z_last % 2 == 0):
                check("T2_N6_parity", False, f"x0={x0} pair=({n_i},{n_j})")
                sys.exit(1)
            if g % 3 == 0:
                n6_both3 += 1
                if z_last % 2 != 0:
                    check("T2_N6_both3", False, f"x0={x0} pair=({n_i},{n_j})")
                    sys.exit(1)
        if pairs >= PAIR_CAP:
            break
        pairs += len(cr) - i - 1
check("T1_N1_universal_collision", True,
      f"pairs={n6_pairs} shared={shared} largest_gcd={largest_shared}")
check("T2_N6_parity", True, f"pairs={n6_pairs} both3={n6_both3}")
check("T3_N3_run_length_identity", t3_ok, f"starts={N_STARTS}")

# ---------- T4: v_3(L_r) — is the lcm 3-free? ----------
rng4 = random.Random(0xBEEF33)
traj, l3_pos, viol = 0, 0, 0
for t in range(400):
    x0 = rng4.randrange(3, 1 << 40) | 1
    w, xs = shortcut_word(x0, 300)
    cr = crossings(w, xs)
    if len(cr) < 3:
        continue
    traj += 1
    L = 1
    pred = 0
    for (n, f, x, s, u) in cr:
        b = v3(u)
        c = u // 3 ** min(b, f)
        L = L * c // gcd(L, c)
        pred = max(pred, max(b - f, 0))
    if v3(L) > 0:
        l3_pos += 1
    if v3(L) != pred:
        viol += 1
check("T4_v3_lcm_formula", viol == 0,
      f"traj={traj} v3(L)>0 on {l3_pos} ({100*l3_pos/max(traj,1):.1f}%) — "
      f"'L_r is 3-free' as an unconditional sentence is {'REFUTED' if l3_pos else 'unrefuted'}; "
      f"v3(L)=max(b-f)^+ holds on all {traj}")

# ---------- T5: lcm-waste, own design ----------
def waste_per(conductors):
    L, tot = 1, 0.0
    for c in conductors:
        if c == 1:
            continue
        L = L * c // gcd(L, c)
        tot += math.log2(c)
    return (tot - math.log2(L)) / max(len(conductors), 1)

print("T5 lcm-waste table: r, log2r-2.5, random30, actual")
rng5 = random.Random(0x5EED)
# harvest actual conductors once (3-part removed), pooled across starts
actual = []
HARD_CAP = 11000
x_seed = (1 << 60) + 1
while len(actual) < HARD_CAP:
    x0 = rng5.randrange(3, 1 << 60) | 1
    w, xs = shortcut_word(x0, 400)
    for (n, f, x, s, u) in crossings(w, xs):
        c = u // 3 ** v3(u)
        if c > 1:
            actual.append(c)
print(f"  harvested actual conductors: {len(actual)}")
t5_rows = []
for r in (10, 100, 1000, 10000):
    rand30 = [rng5.randrange(1 << 29, 1 << 30) | 1 for _ in range(r)]
    wa_r = waste_per(rand30)
    wa_a = waste_per(actual[:r])
    ref = math.log2(r) - 2.5
    t5_rows.append((r, ref, wa_r, wa_a))
    print(f"  r={r:<6d} log2r-2.5={ref:7.2f}  random30={wa_r:7.2f}  actual={wa_a:7.2f}")
# acceptance: monotone growth ~ log2 r; within 1.5 bits of log2 r - 2.5 at r>=100
ok5 = all(abs(row[2] - row[1]) < 1.5 for row in t5_rows[1:]) and \
      all(t5_rows[i][3] < t5_rows[i + 1][3] for i in range(len(t5_rows) - 1))
check("T5_lcm_waste_tracks_log2r", ok5,
      "random30 within 1.5 bits of log2r-2.5 for r>=100; actual strictly increasing")

# ---------- T6: corner pricing arithmetic, exact ----------
K = 205632218873398596256
A = 325919355854421968365
H = A - K
t0 = 11235001691093021257301
log2_t0 = math.log2(t0)
log2_H = math.log2(H)
log2_Khalf = math.log2(K / 2)
print(f"T6 corner: log2_t0={log2_t0:.3f} H={H} log2_H={log2_H:.3f} "
      f"log2(K/2)={log2_Khalf:.3f}")
# rigorous run-count bound: every maximal one-run is followed by >= one zero
# inside the cyclic word, so r <= H. K/2 is the lambda=2 estimate, not a bound.
yield_at = lambda lam, log2r: (log2_t0 - lam) - log2r + 2.5
print(f"  yield(lam=2, log2r=log2(K/2))={yield_at(2, log2_Khalf):.2f} "
      f"(CONVERGE's 7.4)")
print(f"  yield(lam=2, log2r=log2H)   ={yield_at(2, log2_H):.2f} "
      f"(rigorous run-count bound)")
# lambda threshold with the r = K/lambda coupling: yield(lam) >= 5.52
lo, hi = 1.0, 20.0
for _ in range(80):
    mid = (lo + hi) / 2
    if (log2_t0 - mid) - math.log2(K / mid) + 2.5 >= 5.52:
        lo = mid
    else:
        hi = mid
print(f"  lambda threshold with r=K/lambda coupling: {lo:.2f} "
      f"(CONVERGE stated ~4.4)")
check("T6_corner_arithmetic", 5.0 < yield_at(2, log2_Khalf) < 9.0 and lo > 3.0,
      f"margin at lam=2: {yield_at(2, log2_Khalf) - 5.52:.2f} bits (K/2 read), "
      f"{yield_at(2, log2_H) - 5.52:.2f} bits (r<=H read)")

print(f"RESULT: {'PASS' if not FAILS else 'FAIL (' + ', '.join(FAILS) + ')'}")
sys.exit(0 if not FAILS else 1)
