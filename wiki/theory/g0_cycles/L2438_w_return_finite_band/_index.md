---
name: theory/g0_cycles/L2438_w_return_finite_band
desc: "Integer endpoint packing and complete reset-mask coding exclude common-height W cycles on an explicit finite band, using the retained continued-fraction certificate."
tags: []
sources: []
id: L2438
statement: |
  No primitive positive ordinary odd Collatz cycle whose complete
  literal first returns at one dyadic height b=2^H are
  W(k_i,r_i)=(1,k_i,1^r_i), k_i>=2, r_i>=0, with every physical
  state below 4b and every return to
  J_H={h:b<=h<2b,h=3 mod4,3h+1>=4b}, has odd period
  2^512<=K<2^327680. The finite-band conclusion uses the retained
  continued-fraction certificate of L2920 at its recorded standing.
  Without that certificate, the same class is excluded for every
  K>=2^512 with defect Lambda=A log2-K log3>=K^(-1/4).
status: proved
tier: 0
depends_on: [L2915, L2920]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2438_w_return_finite_band

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2438_w_return_finite_band/_proof|_proof]]: An ordinary W height estimate, full local phase coding, and two explicit defect cases prove the restricted finite band.

***

**Standing.** Author-recorded, tier 0, with the inherited certificate
premise explicit. The [proof](_proof.md) counts both boundary runs and
all actual exit labels. It assumes neither coprime totals nor bounded
exit depth. It does not cover arbitrary old suffixes.

**Dependency roles.**
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|L2915
supplies the exact common-height W coordinates and guards]].
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920 supplies
the finite continued-fraction interval certificate]], including all
successor digits through its stated denominator cap; its cycle exclusion
is not extended to omitted letters by this citation.

**How to verify.** Read the proof and L2920's certificate argument.
From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py`
for the local mask reconstruction, endpoint tests and all exposed
base/ratio comparisons. That replay does not rerun or independently
verify the large continued-fraction certificate; its own evidence
remains with L2920.

## Roadmap

The stated restricted band is proved. The general W class still has
K<2^512 and the tail K>=2^327680 with Lambda<K^(-1/4), after
subtracting the separate large-exit and frequency restrictions.
The [[research/g0_cycles/integer_return_cells/_index|complete-source sketch]]
also retains arbitrary-suffix coverage as an open link.
