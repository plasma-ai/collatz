---
name: theory/g2_divergence/L11810_inverse_first_passage_mass
title: "Carry-sensitive inverse first-passage mass"
desc: "An all-length Haar upper bound for literal inverse first passage, with the compulsory source-conditioning limitation."
tags: []
sources: []
id: "L11810"
statement: "Fix real r>=n>=4. Apply E(y)=2y and I(y)=(2y-1)/3 from r. Let W(r,n) be the finite words staying at least n before their final letter and ending below n. For w of length L and A odd inverses write y_w(z)=(2^L z-b_w)/3^A and let C_w be z=b_w*2^(-L) modulo 3^A in Z_3. Then every first-passage endpoint is positive and mu_3(union_{w in W} C_w)<=sum_{w in W}3^(-A(w))<=((n+2)/(r+2))^2. For ordinary integer r,n, the actual point r belongs to that union if and only if a positive integer m<n has T^L(m)=r for some L. If r=T^t(n) and O_t counts its odd source steps, the generic bound after conditioning on the compulsory class z=r modulo 3^O_t is min(1,3^O_t*((n+2)/(r+2))^2)=1. No membership assertion for that actual r follows from the Haar bound."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T10:20:45Z"
updated: 2026-10-29T10:31:57Z
---

# Carry-sensitive inverse first-passage mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11810_inverse_first_passage_mass/_proof|_proof]]: A positive translated potential, prefix stopping, and the exact loss from conditioning on the actual source.

[[theory/g2_divergence/L11810_inverse_first_passage_mass/evidence/_index|evidence/]]: Exact finite checks supporting the stated author-recorded claim, with retained inputs and an explicit scope.

***

The translated potential $f(y)=(y+2)^{-2}$ controls the full affine
inverse maps, including their carries. The [[theory/g2_divergence/L11810_inverse_first_passage_mass/_proof|proof uses a weighted first-passage tree]];
it needs neither a length cutoff nor independence between ternary classes.

**Standing.** Proved, author-recorded (tier 0). The algebraic proof is complete
at the displayed scope; no independent review or Lean warrant is claimed.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/measure_limits|source-conditioning analysis explains why this does not settle the actual-source hitting question]].

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L11810_inverse_first_passage_mass/evidence/main.py`.
It replays exact finite banks, the nine specified conditional masses and
native controls. The infinite assertion rests on the proof, not the finite samples.

## Roadmap

The measure inequality is closed. Acquiring a paid word for an unchanged
minimum remains the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|joining sketch's open source obligation]].
