---
name: theory/g0_cycles/L12361_paid_orbit_band_descent
desc: "An actual source-paid prefix in a finite unit band contradicts least primitive excess when it exceeds the odd-state capacity."
tags: []
sources: []
id: L12361
statement: |
  Let one complete primitive positive 3x+c source have D=2^A-3^K>0,
  cyclic numerators N_i, G=gcd(N_0,D), native forcing c=D/G and
  excess E_s=A-K>0. Let Y_0 be a positive odd integer seed paid by this
  source at its unchanged forcing, and let Y_0,...,Y_h be its actual
  shortcut orbit, with exact exponents f_0,...,f_(h-1). Suppose an
  integer B>=3 satisfies c<Y_j<=B*c for every j, sum(f_j-1)<E_s,
  and h+1>floor((B-1)/2). Then the source cannot simultaneously be
  ordinary (c=1) and globally least among primitive nontrivial positive
  ordinary cycles in rank(E,b,m). No uniform supplier of such a seed
  and prefix is asserted, and the inequalities at c>1 alone give no
  native-cycle contradiction.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:16:49Z
---

# theory/g0_cycles/L12361_paid_orbit_band_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12361_paid_orbit_band_descent/_proof|_proof]]: Odd-state pigeonhole, actual unit rows and the original primitive excess give the conditional descent.

***

**Standing.** Author-recorded, tier 0. The conditional proof and finite
checks have not received independent examination. L526 and both ordinary
source-selection gaps remain open.

**Role.** The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/_index|source-conditioned trapping-or-return sketch]]
requires a theorem selecting such a band or another strict certificate
from all rows of one least ordinary source. The rational counterexample
to [[theory/g0_cycles/L12360_binary_first_floor_coverage/_index|fixed first-floor coverage]]
has a four-step band, so that failure does not close this repair.

**Verification.** The
[[research/g0_cycles/recursive_denominator_targets/source_conditioned_bounds/phase_local_intervals/evidence/_index|shared exact replay]]
reconstructs the native prefixes, full divisor payment, repeated
presentations, original excess charges and signed controls.

## Roadmap

The conditional consumer is proved at author standing. Uniform selection
for either arbitrary ordinary binary sources or arbitrary ordinary
nonbinary sources remains an independent open obligation.
