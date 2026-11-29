---
name: theory/g2_divergence/L4512_negative_pole_strip_transport
title: "Negative pole strips transfer divergence and H2"
desc: "An unbounded affine companion transports divergence and bounded output depth under a negative pole strip, subexponential normalized drift and a weighted reset budget."
tags: []
sources: []
id: L4512
statement: |
  Let x_t and y_s be literal positive integer shortcut 3x+1 orbits,
  with x_t divergent. Let increasing cofinal anchor times t_j,s_j
  satisfy 1<=s_(j+1)-s_j<=L, and let
  y_(s_j)=a_j*x_(t_j)+b_j, a_j>0. Put delta_j=b_j+1-a_j,
  and suppose -M<=delta_j<=-epsilon<0 for fixed M>=epsilon>0.
  Write P_x(t),P_y(s) for cumulative branch multipliers from time zero
  and C_j=a_j*P_x(t_j)/P_y(s_j). Assume log^+(C_j)=o(s_j).
  For each edge, propagate its affine rule by the exact input and output
  branch compositions, before a possible one-point terminal reset, and
  let delta*_(j+1) be that forced rule's pole gap. Put
  g_j=delta_(j+1)-delta*_(j+1). Suppose the sum of max(g_j,0) over
  every consecutive block of complete edges lying in one output odd
  run is at most G, for a fixed finite G>=0. If sup_t x_t/P_x(t)<infinity,
  then y_s is divergent and eventually has odd runs of length at most
  2L+ceil((log(M/epsilon)+G/epsilon)/log(3/2)), hence is H2.
  The finite-completion hypothesis follows for ordinary divergent
  inputs from L683. Without that premise it can instead be replaced by
  log(t_j+1)=o(s_j). In particular, an exactly transported rule without
  resets has C_j constant and g_j=0, so the negative strip and bounded
  output edge lengths suffice under L683, with no comparison of clocks
  and no sign restriction on b_j.
status: proved
tier: 0
lean: Collatz.L4512.claim
depends_on: [L683, L1012]
created: 2026-10-26T20:22:08Z
updated: 2026-11-25T01:24:40Z
---

# Negative pole strips transfer divergence and H2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4512_negative_pole_strip_transport/_proof|_proof]]: Finite real completion excludes a positive output cycle, and a negative shifted-coordinate strip bounds output odd runs even with controlled resets.

***

**Standing.** Author-recorded proof, tier 0. The explicit finite-completion
version and its logarithmic-clock alternative are proved directly. The
unrestricted ordinary-input corollary uses the retained tier-0 conclusion
of [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 that the reciprocal sum over the odd input values is finite]].
No new verification standing for that premise is asserted. The declaration
named in the `lean:` field, `Collatz.L4512.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses the Lean proofs of L683 and L1012. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0).

The number of affine rules, their denominators, and their positive slopes
need not be bounded. Offsets may have either sign. The hypotheses control
the shifted relation $y+1=a(x+1)+\delta$, rather than impose a positive
minimum on $a$.

## How to verify

The [proof](_proof.md) establishes the infinite implication, including the
reset terms. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared exact evidence checks shifted branch identities and controls]];
those finite checks do not establish the required infinite budgets.

## Roadmap

The conditional transport theorem is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/shadow_transport|original-source construction]]
still needs an integer source and an infinite companion satisfying these
bounds. Small unweighted coefficient changes do not supply the normalized
drift bound.
