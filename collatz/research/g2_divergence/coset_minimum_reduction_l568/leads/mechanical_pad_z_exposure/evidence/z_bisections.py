#!/usr/bin/env python3
"""RESOLVE 4.3 — the two exact ceiling bisections, persisted as a script.

Re-runs (verbatim logic) the two inline bisections whose outputs are
z_ceiling_exact.log and z_shifted.log:

  (1) prefix window W[:25780], d = 1 at phase 569: exact largest firing
      b0 for the Theorem-Z cell test 2^(L-d) > (D*2^b0 + c_phi)^(d+1);
  (2) shifted window W[1:1+L]: d = 0 plateau end and exact largest
      firing b0 for the Theorem-A single-run test 2^L > D*2^b0 + c_phi;

plus the rung (84,53) law check (plateau end 568, exact ceiling 208).
Bounded: L <= 53000, b0 bisections inside stated brackets. Exact
integers everywhere; stdlib only.
"""

from z_extension import (affine, christoffel, mechanical_bits,
                         phase_defect_counts)

# ---- rung (1054, 665) -----------------------------------------------
P, K = 1054, 665
profile = christoffel(P, K)
D = 3 ** K - (1 << P)
mech = mechanical_bits(53000)

# (1) prefix window, plateau edge
L, d = 25780, 1
dv = phase_defect_counts(profile, L, mech)
assert min(dv) == 1 and dv[569] == 1
c569 = affine(profile[569:] + profile[:569])[1]
lo, hi = 11250, 13000
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if (1 << (L - d)) > (D * (1 << mid) + c569) ** (d + 1):
        lo = mid
    else:
        hi = mid
print(f"(1) prefix W[:25780], d=1, phase 569: largest firing b0 = {lo}")
assert lo == 11849

# (2) shifted window W[1:]
shift = mech >> 1


def pdc(bits, length):
    reps = (length + P) // P + 1
    pb = 0
    for i, b in enumerate(profile * reps):
        if b:
            pb |= 1 << i
    mask = (1 << length) - 1
    return [((pb >> ph) & mask ^ (bits & mask)).bit_count()
            for ph in range(P)]


lo, hi = 20000, 52999
assert min(pdc(shift, lo)) == 0
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if min(pdc(shift, mid)) == 0:
        lo = mid
    else:
        hi = mid
l_star = lo
dvs = pdc(shift, l_star)
ph0 = dvs.index(0)
print(f"(2) shifted W[1:]: d=0 plateau end L* = {l_star}, phase {ph0}, "
      f"min defects at L*+1 = {min(pdc(shift, l_star + 1))}")
assert l_star == 25779 and ph0 == 570
c570 = affine(profile[ph0:] + profile[:ph0])[1]
lo, hi = 11849, 30000
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if (1 << l_star) > D * (1 << mid) + c570:
        lo = mid
    else:
        hi = mid
print(f"(2) shifted-window largest firing b0 = {lo} "
      f"(fire {(1 << l_star) > D * (1 << lo) + c570}, "
      f"no-fire at +1 {(1 << l_star) > D * (1 << (lo + 1)) + c570})")
assert lo == 24739
thr = ((1 << (lo + 5)) // 3 ** 28) * 1023 // 1024 - 32
print(f"(2) slow-witness exclusion threshold: x_r < 2^{thr.bit_length() - 1}")
assert thr.bit_length() - 1 == 24699

# ---- rung (84, 53) law check ----------------------------------------
P2, K2 = 84, 53
prof2 = christoffel(P2, K2)
D2 = 3 ** K2 - (1 << P2)
mech2 = mechanical_bits(1200)
for L2 in range(500, 700):
    if min(phase_defect_counts(prof2, L2, mech2)) > 1:
        break
l2_star = L2 - 1
dv2 = phase_defect_counts(prof2, l2_star, mech2)
d2min = min(dv2)
ph2 = dv2.index(d2min)
c2 = affine(prof2[ph2:] + prof2[:ph2])[1]
lo, hi = 1, 2000
while lo + 1 < hi:
    mid = (lo + hi) // 2
    if (1 << (l2_star - d2min)) > (D2 * (1 << mid) + c2) ** (d2min + 1):
        lo = mid
    else:
        hi = mid
print(f"(3) rung (84,53): plateau end {l2_star} (= 84+485-1 = 568), "
      f"min defects {d2min} at phase {ph2}, largest firing b0 = {lo}, "
      f"law predicts {(84 + 485) // 2 - D2.bit_length()}")
assert l2_star == 568 and lo == 208 == (84 + 485) // 2 - D2.bit_length()

print("ALL BISECTIONS REPRODUCED — 5/5 asserted values")
