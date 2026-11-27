---
name: theory/g2_divergence/L4952_p5_prefix_transport_zero_fibre
title: "Common-prefix transport isolates the selected zero fibre"
desc: |
  L4952: A lossless zero-fibre filter and a two-coordinate translation label
  separate all nonzero supports at band ratios at least 5/2, leaving exactly N_b N_c.
tags: []
sources: []
id: L4952
statement: |
  Use L4250's full sets F_b,P_b and N_b=|F_b intersect P_b|. For a in F_b,
  let (J,O,E) be its first complete P5 prefix crossing ceil(b/2) shortcut
  steps, and a_1=(3^O a+E)/2^J. Retain (a,p) only if a=p modulo 2^J
  and p_1=(3^O p+E)/2^J belongs to D={z>=4:v2(z) in {2,3}}.
  Let rhat_b(t,u) count these labelled pairs at (t,u)=(a-p,a_1-p_1).
  Then rhat_b(0,0)=N_b. Every retained nonzero u has
  b/3<=v3(u)<(17b+7)/24. Thus for integers b>=3 and c>=5b/2,
  sum_(t,u) rhat_b(t,u)rhat_c(t,u)=N_b N_c.
  The same construction at ceil(b/5) has
  2b/15<=v3(u)<(41b+20)/60 and the same identity for c>=6b.
  These are exact identities, not bounds for the remaining zero-fibre count.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# Common-prefix transport isolates the selected zero fibre

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4952_p5_prefix_transport_zero_fibre/_proof|_proof]]: L4952: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Scope.** The full sets are those defined for
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's original translation count]].
No bound from L4250 is needed for the identity. The added prefix filter and
second label impose extra conditions on its original collisions.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/carry_transport|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The transport identity is complete. An upper bound for its common zero
component remains open. Nonzero support orthogonality alone cannot supply
the original factorial or separated-band estimate.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
