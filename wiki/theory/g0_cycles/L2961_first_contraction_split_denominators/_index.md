---
name: theory/g0_cycles/L2961_first_contraction_split_denominators
desc: "The two rational fixed points at an interior first contraction have exact gap-controlled denominators, which ordinary source integrality need not remove."
tags: []
sources: []
id: L2961
statement: >-
  Let a primitive positive ordinary odd 3x+c cycle, with c positive odd, be rooted at its minimum m and have first coefficient contraction at j<K. Let x_j=m+2*kappa, B be the prefix weight, l=K-j, C be the suffix weight, S1,S2 their unit translations, and D1=2^B-3^j, D2=2^C-3^l. Then D1,D2>0, 0<kappa<c*j/6, c*S1=D1*m+2^(B+1)*kappa, c*S2=D2*m-2*3^l*kappa, and c*(D2*S1-D1*S2)=2*(2^(B+C)-3^K)*kappa. The positive fixed points zeta_i=c*Si/Di obey zeta_2<m<zeta_1 and have exact reduced denominators Di/gcd(Di,kappa). Shared past length h and future weight F imply 2^(F+1)*3^h divides 2*kappa. In particular the smaller fixed point is ordinary exactly when D2 divides kappa; the positive ordinary offset cycle through 5 with forcing 19 and word (1,1,2,4,3) has smaller fixed point 19/5. No unit-only interior exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:45:02Z
---

# theory/g0_cycles/L2961_first_contraction_split_denominators

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2961_first_contraction_split_denominators/_proof|_proof]]: The two rational fixed points at an interior first contraction have exact gap-controlled denominators, which ordinary source integrality need not remove.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
the declared exact evidence support the stated scope. No independent
verification, formalization, or solution of L526 is claimed.

**Dependency scope.** The prefix estimate, positivity, block composition, denominators and context divisibility are proved directly. [[theory/g0_cycles/L2958_first_contraction_localization/_index|The localization theorem]] gives a separate qualified height bound; none of its logarithm estimates is needed here.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/main.py
```

The evidence checks the declared finite domains and retained witnesses;
the general deductions use the written proof. Cached output is not a premise.

## Roadmap

The scoped proposition is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/_index|uniform closed-source context and nonvanishing supplier]]
remains open.
