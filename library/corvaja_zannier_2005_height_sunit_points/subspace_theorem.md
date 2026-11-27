---
name: corvaja_zannier_2005_height_sunit_points/subspace_theorem
title: "Classical Subspace Theorem interface for an ordered run bank"
desc: "The rational-place specialization and projective normalization used by the fixed-run bank argument; statement checked, source proof not reconstructed."
tags: []
sources: []
created: 2026-10-27T19:15:26Z
updated: 2026-10-27T20:36:05Z
---

# Classical Subspace Theorem interface for an ordered run bank

***

## Source and read scope

P. Corvaja and U. Zannier, *A lower bound for the height of a rational
function at S-unit points*, arXiv:math/0311030v2, section 2, printed/file
page 3, states the classical Subspace Theorem after the height definitions.
The displayed theorem and these definitions were checked against the
page image of that edition. The publication citation is Monatsh. Math.
144 (2005), 203-224; no comparison with the journal edition is claimed.
The source refers to its references [11,12] for the theorem's proof.
Those proofs are not reconstructed or independently verified here.

This bounded statement reading is separate from the Corollary 1 reading
and its INCOMPLETE review on the [source card](_index.md). It neither
changes that review nor consumes the Main Theorem, Corollary 1, Lemma 1,
or the different ENS paper's near-S-unit theorem.

## Imported rational specialization

Use Q with the usual absolute value and |p|_p=p^(-1). For a nonzero
rational vector P of dimension N, write ||P||_v=max_i |P_i|_v and
H(P)=product over all places of ||P||_v. Fix a finite set of places
containing infinity, N independent rational linear forms L_(i,v) at
each selected place, and delta>0. The points for which

```text
product_(v in S) product_(i=1..N) |L_(i,v)(P)|_v / ||P||_v
  < H(P)^(-N-delta)
```

hold are contained in finitely many proper rational linear subspaces.
Each denominator is inside its i-factor. The forms, dimension and
delta are fixed before applying the theorem. No bound for the heights
of these exceptional spaces is imported. For an integer vector with
coordinate gcd g, its projective height is max_i |P_i|/g.

## Consuming argument and limitations

[[../wiki/theory/g2_divergence/L4766_fixed_run_bank_height/_index|L4766 uses S={infinity,2,3} and one arbitrary ordinary coefficient]].
It computes the normalized product as
11*h0*K_pat*2^(-q)/X^N, paying the arbitrary h0 and every fixed
merged coefficient. It handles the exceptional hyperplanes by its own
valuation-gap induction. The theorem itself does not say those
exceptions are empty or that their constants are uniform in N.

[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/seed_bounds|The two-coordinate specialization]] uses
(X,1), forms (X,Y) at infinity and three, and (X-9Y,Y) at two.
Every exceptional rational line then contains at most one such affine
point. The claimed finite exceptions belong to that specialization,
not to arbitrary higher-dimensional affine slices.

[[../wiki/theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770 uses two arbitrary nonzero integer coordinates]]
with coordinate forms at infinity and three, and (X+Y,Y) at two.
It pays both parts coprime to six and closes the exceptional rational
lines using their fixed dyadic cancellation. The conditional
[[../wiki/theory/g2_divergence/L4771_charged_periodic_power_bound/_index|periodic-power application]]
then pays its moving target and reduced denominator explicitly.
These are author arguments, not new verification of the source theorem.

**Verification standing.** Author-recorded statement reading and explicit
specializations. The source theorem is an external classical premise;
there is no complete proof reconstruction or new independent review.
