---
name: theory/g2_divergence/L11331_coupled_polynomial_consumer
title: A coupled polynomial consumer for two original directions
desc: "Published S-unit finiteness excludes a sublinear product of two local prices and their residual cores, hence a sublinear paid product on one fixed source."
tags: []
sources: []
id: L11331
statement: |
  Assume Evertse (1984), Corollary 1, at S_0={2,3} and tuple length
  three. Write nonS(z)=abs(z)/(2^v2(z)*3^v3(z)) for z nonzero.
  For every fixed real theta<1, only finitely many positive integers X
  admit primitive integer rows (a,b),(c,e), a,c>0, with nonzero
  values Z1=aX+b, Z2=cX+e and ae-bc nonzero, such that
  M=max(a,abs(b))*max(c,abs(e))*nonS(Z1)*nonS(Z2)<=X^theta.
  For one fixed positive ordinary shortcut source n and two distinct primitive original
  rays (Ai,Bi), Ai>0, Ei=Ai*n+Bi nonzero, put
  Qi=2^v2(Ei)/(Ai+abs(Bi)) and let Pi be their primitive local prices.
  Then M<=n^2 R, where R=(P1/Q1)*(P2/Q2). Consequently, for any
  fixed C>0 and delta>0, pairs with R<=C*X^(1-delta) occur only at
  bounded values X on that source, even when the two original rays vary.
  The primitive three-term tuple in the proof is invariant when a fixed
  pair is transported. The conclusion is qualitative and supplies no rows.
status: proved
tier: 0
depends_on: [L11328]
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# A coupled polynomial consumer for two original directions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_proof|_proof]]: A complete elementary coupling and localization argument, conditional on Evertse's published qualitative finiteness theorem.

[[theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence/_index|evidence/]]: Exact elementary consumer, original-source and transport checks, with finite sharpness and valuation-window countertests.

***

**Standing.** Author-recorded, tier 0, conditional on the published
[[../library/evertse_1984_sums_of_s_units/corollary_1|Corollary 1 that supplies finiteness of primitive nondegenerate integer tuples]].
Its page-227 hypotheses are checked against the print; its external proof
is not reconstructed or independently verified here. The
[_proof.md](_proof.md) gives the elementary specialization, complete
contents, localization and fixed-source deduction. The bound is ineffective.

**Dependency roles.**
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328 supplies complete local normalization and the ordinary-source quality bound]].
The map-free first assertion does not require that dependency.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|literal renewal sketch would supply the cofinal paid pairs this consumer needs]].
That supplier remains open. The same specialization with primes 2 and 5
holds for the five map; it provides no three-map separator.

## How to verify

Read the proof and its stated published input. From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11331_coupled_polynomial_consumer/evidence/main.py
```

The exact finite checks cover elementary identities, actual transport and
counterexamples to treating necessary valuation conditions as sufficient.
They do not verify the published theorem or certify an infinite supplier.

## Roadmap

The conditional consumer is complete at author standing. The linked sketch
must still acquire new literal directions with a cofinal sublinear paid product.
