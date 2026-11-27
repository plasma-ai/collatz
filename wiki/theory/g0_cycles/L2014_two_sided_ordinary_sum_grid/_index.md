---
name: theory/g0_cycles/L2014_two_sided_ordinary_sum_grid
desc: "Both odd inverse phases strengthen the adjacent-word sum grid by a factor of 2^(H+1)."
tags: []
sources: []
id: L2014
statement: |
  Let H>=1, B=2^H, and let delta be an odd divisor of B+1; put
  k=(B+1)/delta. Consider two finite constant-height 3x+1 trajectory
  pairs with positive odd ordinary inverse phases, with coordinates
  z=(l+B*sigma)/(B+1), W=l-B*sigma, and Z=delta*z integral at every
  displayed phase. Suppose their central W values agree and they have
  identical incoming and outgoing normalized exponent words and reversal
  flags. Let the incoming word have length q_minus and the outgoing word
  length q_plus and total A_plus. Then the central differences satisfy
  2^(A_plus+H+2)*3^q_minus | Delta Z and
  k*2^(A_plus+1)*3^q_minus | Delta sigma.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# theory/g0_cycles/L2014_two_sided_ordinary_sum_grid

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2014_two_sided_ordinary_sum_grid/_proof|_proof]]: Backward sum integrality and forward odd inverse phases give coprime factors of the central difference.

***

At a normal step both literal exponents equal the normalized exponent
$\alpha$. At a reversal they are $\alpha+H,\alpha-H$, with
$\alpha>H$, and the pair is reoriented. Thus
$2^\alpha z'=3z+1$ and
$2^\alpha W'=\varepsilon(3W-(B-1))$.
Incoming and outgoing words include their complete reversal flags, not
only their lengths and totals.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
ordinary-integer divisibility argument; neither closure nor global
minimality is needed. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|exact local evidence]]
checks the enlarged grid on pairs with both actual residual denominators.

## Roadmap

The divisibility is proved at author standing. It yields an occurrence
bound only after a size bound and a finite set of tagged words are supplied.
[[theory/g0_cycles/L2015_residual_height_unbounded_local_lifts/_index|The H37 local family]]
shows that local inverse integrality alone cannot supply that size bound.
