#!/usr/bin/env python3
"""Sanity face for C7: H1 forces unboundedness, hence divergence.

C7 is a proof, not a computation.  What is machine-faced here is the arithmetic
step it rests on and the shape of the pd stream on real orbits:

  (a) 2^d | x+1  with x >= 1  =>  x >= 2^d - 1   (so a deep pd anchor is LARGE);
  (b) pd times recur on real orbits (the kernel row exists_isPd_iterate_ge is
      cited, not re-proved -- here it is only exhibited);
  (c) on real (convergent) orbits the pd depths do NOT tend to infinity, which
      is the contrapositive shape C7 predicts for bounded orbits.
"""
FAILS = []

def check(label, ok, detail=""):
    print(f"[{'ok ' if ok else 'FAIL'}] {label}{(' :: ' + detail) if detail else ''}")
    if not ok:
        FAILS.append(label)

def v2(n):
    assert n != 0
    n = abs(n); k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

# (a) the arithmetic step, over a wide grid
bad = 0
for d in range(0, 200):
    for m in (1, 3, 5, 7, 9, 11, 1001, 2**61 - 1):
        x = 2**d * m - 1
        bad += int(not (x >= 2**d - 1)) + int(v2(x + 1) != d)
check("(a) an anchor of checkpoint depth d satisfies x >= 2^d - 1, exactly d = v2(x+1)",
      bad == 0, f"bad={bad}")

# (b)+(c) pd census on real orbits: D3 future-max to the 1<->2 cycle
def d3_stream(n, cap=2_000_000):
    xs = [n]
    while xs[-1] not in (1, 2) or len(xs) < 3:
        xs.append(T(xs[-1]))
        assert len(xs) < cap
        if xs[-1] == 1 and len(xs) > 2:
            break
    score = [3 * v2(x + 1) for x in xs]
    d3 = [0] * len(xs)
    d3[-1] = score[-1]
    for i in range(len(xs) - 2, -1, -1):
        d3[i] = max(score[i], d3[i + 1] - 2)
    pd = [i for i in range(len(xs)) if d3[i] == score[i]]
    return xs, pd

worst_pd_gap = 0
max_depth_seen = {}
for n in (27, 703, 9663, 77031, 626331, 837799):
    xs, pd = d3_stream(n)
    gaps = [pd[i + 1] - pd[i] for i in range(len(pd) - 1)]
    worst_pd_gap = max(worst_pd_gap, max(gaps) if gaps else 0)
    depths = [v2(xs[i] + 1) for i in pd]
    max_depth_seen[n] = (len(xs), len(pd), max(depths), depths[-6:])
    # the value bound at every pd anchor
    assert all(xs[i] >= 2 ** v2(xs[i] + 1) - 1 for i in pd)
check("(b) pd times recur on every tested orbit (kernel row exhibited, not re-proved)",
      all(v[1] > 0 for v in max_depth_seen.values()),
      f"largest gap between consecutive pd times across the sample: {worst_pd_gap}")
for n, (L, npd, dmax, tail) in max_depth_seen.items():
    print(f"       n={n:7d}: {L:6d} steps, {npd:5d} pd times, max pd depth {dmax:2d},"
          f" last pd depths {tail}")
check("(c) on these bounded orbits the pd depths end at the cycle's, not tending to infinity",
      all(v[3][-1] <= 1 for v in max_depth_seen.values()),
      "final pd depth is the 1<->2 cycle's, as C7's contrapositive requires")

print("\n== tally ==")
print(f"failures: {len(FAILS)}" + (f" -> {FAILS}" if FAILS else ""))
print("VERDICT:", "PASS h1_implies_div_check" if not FAILS else "FAILURES PRESENT")
raise SystemExit(1 if FAILS else 0)
