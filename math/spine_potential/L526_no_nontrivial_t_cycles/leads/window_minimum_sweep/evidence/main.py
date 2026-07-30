"""2.1  Measuring, not guessing: what the corner window's minimum test costs.

The forced level sequence of a candidate minimum n is not an extra mechanism --
it IS n's Syracuse trajectory.  Exactly: mod 2^B, Delta = -3^K, so
v_2(n*Delta - 3^K) = v_2(3^K (n+1)) = v_2(n+1), and the classical
trailing-ones identity says the first deviation level of n's word is exactly
v_2(n+1).  So "decode the forced low pattern of n" = "iterate Syr(n)".

That makes g1's census branch measurable.  A cycle minimum must satisfy the
minimum test: every element of its orbit is >= n.  This script measures, over
uniform random odd samples inside the certified live window, how many odd steps
a candidate survives before its orbit drops below n -- which is the per-integer
cost of sweeping the window.  Output IS the result; exits 0.
"""

import random

K = 205632218873398596256
FLOOR_T = 11235001691093021257301          # certified floor(T) = floor(F)
XSTAR = 17233559145553948757361
LO = FLOOR_T + 2 ** 58                     # live window starts above F + 2^58
SAMPLES = 200000
random.seed(20260729)                      # fixed seed: deterministic rerun


def survival(n, cap=4000):
    """Odd steps until the orbit drops below n; cap = give up (a survivor)."""
    x = n
    for j in range(1, cap + 1):
        y = 3 * x + 1
        a = (y & -y).bit_length() - 1      # v_2(y)
        x = y >> a
        if x < n:
            return j
        if x == n:
            return -j                      # a cycle (would be a discovery)
    return None


hist = {}
cycles = []
survivors = []
total_steps = 0
for _ in range(SAMPLES):
    n = random.randrange(LO | 1, XSTAR + 1, 2)
    s = survival(n)
    if s is None:
        survivors.append(n)
        total_steps += 4000
        continue
    if s < 0:
        cycles.append((n, -s))
        continue
    hist[s] = hist.get(s, 0) + 1
    total_steps += s

print(f"window: ({LO}, {XSTAR}]   samples: {SAMPLES}   seed 20260729")
print(f"cycles found: {len(cycles)}   (any nonempty list would be the kill)")
print(f"samples surviving the 4000-step cap: {len(survivors)}")
print(f"mean odd steps to death: {total_steps / SAMPLES:.4f}")
print("death-step histogram (step: count), first 16 steps:")
for j in sorted(hist)[:16]:
    print(f"   {j:3d}: {hist[j]:8d}   ({hist[j]/SAMPLES:.6f})")
tailc = sum(c for j, c in hist.items() if j > 16)
print(f"   >16: {tailc:8d}   ({tailc/SAMPLES:.6f})")
deep = sorted((j for j in hist if j > 40))
print(f"deepest deaths observed: {deep[-6:] if deep else None}")

live_odds = 2999134612042387894158
print()
print(f"exact live population (L370-reconciled): {live_odds}")
print(f"=> measured sweep cost ~ {live_odds} * {total_steps/SAMPLES:.4f}"
      f" ~ {live_odds * total_steps / SAMPLES:.3e} odd steps")
print(f"   each odd step = one 74-bit multiply-add plus a v_2")
print(f"   for scale: the published verification limit is 2^71 = {2**71}"
      f" integers taken to FULL convergence")
print(f"   window integers / 2^71 = {live_odds / 2**71:.4f}")
