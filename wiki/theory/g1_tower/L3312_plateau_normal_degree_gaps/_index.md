---
name: theory/g1_tower/L3312_plateau_normal_degree_gaps
desc: |
  A literal formal H1 source has unbounded ratios of consecutive Pade degrees;
  its long plateau contacts nevertheless give positive, fully paid bank forms.
tags: []
sources: []
id: L3312
statement: |
  There is a literal unit-gap reset word with initial depth 2,
  nondecreasing depths tending to infinity and depth increments in {0,1},
  whose source Phi(z)=sum 2^j z^p_j has Delta_j=p_(j+1)-p_j=o(p_j)
  and whose consecutive formal continued-fraction denominator degrees
  have unbounded ratios. It is a formal H1 word, not a positive integer
  orbit. Explicit coprime approximants (A_s,B_s) have degree bound D_s,
  contact N_s with N_s/D_s tending to infinity, and consecutive normal
  degrees D_s,N_s-D_s. At every integer E with D_s<E<N_s-D_s, the
  complete degree-E, contact-2E source has evaluated rank exactly one
  at 2/3. For f=z^2 Phi their original-bank images u_s,v_s
  are both positive integers, have complete weighted coefficient price
  less than 10*3^(D_s+2), and have common bank precision N_s+2.
  Consequently this particular entire word has no positive integer bank.
status: proved
tier: 0
depends_on: [L3309]
created: 2026-10-27T22:10:23Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3312_plateau_normal_degree_gaps

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3312_plateau_normal_degree_gaps/_proof|_proof]]: Long literal constant-depth blocks force large continued-fraction jumps, and their explicit positive rational approximants pay the complete prefix.

[[theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence/_index|evidence/]]: Exact source contact, coprimality, continued fractions, positive images and the sign-control root.

***

**Standing.** Author-recorded, tier 0; no independent review is claimed.
This is a counterexample to bounded normal-degree ratios inferred from
formal H1 alone. It does not show that the exceptional cuts obstruct
positive-integer exclusion: their same explicit approximants exclude
this entire word by a first-form argument.

The source has the exact literal coefficients, unlike
[[theory/g1_tower/L3311_boundary_prescribed_bank/_index|the prescribed-bank controls]].
The positive-bank exclusion is a source-coordinate form of the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/orbit_scope|whole-prefix plateau bound]].
It does not supply a theorem for arbitrary irregular H1 words or
quantitative spacing for
[[theory/g1_tower/L3309_endpoint_pade_rank/_index|all cofinal endpoint cuts]].

The distinction matters for a spacing-based repair of a metric argument:
a generic spacing premise is false, but this example has a cheaper
alternative certificate. Neither fact proves an all-source dichotomy.

## How to verify

Read the explicit construction and degree/contact calculation. From the
repository root run:

    uv run --no-sync python wiki/theory/g1_tower/L3312_plateau_normal_degree_gaps/evidence/main.py

## Roadmap

The stated unbounded Padé-degree-ratio construction and its positive-bank exclusion are closed at author standing (tier 0; no independent review or Lean formalization). Establishing an all-source exclusion or dichotomy across arbitrary irregular H1 words in [[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/orbit_scope|the orbit-scope analysis]] remains open.
