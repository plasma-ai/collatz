---
name: theory/g0_cycles/L2560_positive_window_box_obstruction
desc: "An exact fractional-linear bound excludes E below twelve for two admitted targets throughout a specified positive-window rounding box."
tags: []
sources: []
id: L2560
statement: |
  Let w=(1^12,2,3,7), v1=(1,1,1,1,1,1,4,1,3,2,1,2,2,1,2), and
  v2=(2,1,2,1,3,1,1,2,1,2,1,1,2,3,1). Let x be the normalized source
  cycle, S its periodic extended prefix, F_jt=2^S(j-t), C_t=3^t, Z=F*C,
  and rho=2^24/3^15. For every B>=0 with U=F*B satisfying
  Z_j/sqrt(rho)<=U_j<=sqrt(rho)*Z_j, all source window means
  sum_t B_t*F_jt*x_(j-t)/U_j are at most
  19571675527308097573489/503677990982184994989<39. Each target maximum
  exceeds that bound plus twelve. Consequently any bijective target labeling
  satisfying y_label(j)=mean_j+E_j has some E_j>12 for either target.
  This rules out only this independent rounding box, not all positive windows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:41:47Z
---

# theory/g0_cycles/L2560_positive_window_box_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2560_positive_window_box_obstruction/_proof|_proof]]: An exact fractional-linear bound excludes E below twelve for two admitted targets throughout a specified positive-window rounding box.

***

**Standing.** Author-recorded proof, tier 0, in [[theory/g0_cycles/L2560_positive_window_box_obstruction/_proof|the complete scoped argument]]. No independent verification is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/main.py` for the exact witnesses and finite controls. Universal implications rest on the written proof.

## Roadmap

The stated claim is complete at author standing. The [[research/g0_cycles/higher_support_literal_descent/source_refinement/_index|source-refinement sketch]] still lacks a changed nontrivial ordinary target of lower original rank; this result does not supply it.
