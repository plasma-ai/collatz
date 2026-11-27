---
name: theory/g2_divergence/L9445_binary_finite_source_exclusion
title: A finite source exclusion from long normal-order gaps
desc: "No integer binary trajectory 128y'=243y-115s with 2<=y0<=2^2000 survives 30001 steps; long Hankel gaps replace a small-coefficient propagation assumption."
tags: []
sources: []
id: L9445
statement: |
  There do not exist integers y_0,...,y_30001 and binary digits
  s_0,...,s_30000 satisfying 2<=y_0<=2^2000 and
  128 y_(j+1)=243 y_j-115 s_j for every 0<=j<30001.
  In particular every infinite ordinary integer trajectory of this
  binary recurrence with y_0>1 would have y_0>2^2000.
status: proved
tier: 0
depends_on: [L9444, L4350]
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# A finite source exclusion from long normal-order gaps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9445_binary_finite_source_exclusion/_proof|_proof]]: A forced Hankel gap gives a bounded-height recurrence; rational-root removal and propagation on that whole gap contradict the positive geometric component.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. This finite source bound does not exclude
all positive binary sources and does not settle L528.

**Dependency roles.**
[[theory/g2_divergence/L9444_integral_kernel_forcing/_index|L9444 forces a long interval of vanishing leading Hankel determinants]].
The normal-order jump identity in
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350's proof turns such an interval into one long exact rational recurrence]].
The [proof](_proof.md) states the identity, bounds every coefficient,
and excludes its possible rational root at 243/128 before using it.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/_index|research account explains why this is a bounded-strength repair of the structured branch]].
For the original two-word shortcut grammar, the coordinate
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|y=(115(x+1)+172)/36 identifies which original sources the bound covers]].
The theorem itself does not require that residue class.

## Roadmap

The stated finite exclusion is proved at author standing. Exclusion of
arbitrarily large fixed sources and extraction of this binary grammar
from arbitrary H2 remain open.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence/main.py`.
The checks certify the exact endpoint inequalities and finite identities;
the deduction for all sources in the stated interval is written in the
proof and is not a census.
