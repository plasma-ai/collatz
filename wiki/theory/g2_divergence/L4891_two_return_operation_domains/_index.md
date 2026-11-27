---
name: theory/g2_divergence/L4891_two_return_operation_domains
title: "Domains and finite reductions for two return operations"
desc: "Exact original-prefix domains, finite ternary resonance tests, and a commutator cylinder obstruction."
tags: []
sources: []
id: L4891
statement: |
  Let two actual paired carry returns of one positive ordinary half-source h
  have starts t_i, lengths L_i, positive weights r_i and pulled-back
  centers kappa_i as in L4889. Put beta_i=3^r_i/2^L_i and
  H_i(z)=beta_i(z+kappa_i)-kappa_i. Prescribed deletion of j copies
  has domain v2(z+kappa_i)>=t_i+jL_i; inverse insertion has domain
  v2(z+kappa_i)>=t_i. These operations preserve a common future on
  both tracks when applied in their domains. If V_i=v2(h+kappa_i)
  are finite and v3(kappa_i)=-d_i<0, all positive power pairs of
  two distinct-center operations capable of an ordinary final value
  lie in the explicit finite candidate set in the proof. Under these
  negative-valuation hypotheses, equal centers allow only identity
  integral compositions. The commutator applying
  H_1^-1,H_2^-1,H_1,H_2 is translation by
  delta=(beta_1-1)(beta_2-1)(kappa_1-kappa_2). If valid and nonzero,
  t_2<=v2(delta)<t_1; it leaves its own starting cylinder and cannot
  be repeated there. For a single actual deletion H_i(h), ordinary
  integrality is equivalent to v3(kappa_i)>=0. No occurrence or
  useful positive original-source price on a bad orbit is asserted.
status: proved
tier: 0
depends_on:
  - L4889
created: 2026-10-28T10:30:16Z
updated: 2026-10-28T10:43:29Z
---

# Domains and finite reductions for two return operations

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4891_two_return_operation_domains/_proof|_proof]]: Proofs of exact loop domains, finite all-power candidate bounds and nonrepeatable commutator translations.

[[theory/g2_divergence/L4891_two_return_operation_domains/evidence/_index|evidence/]]: Exact integer and rational checks with finite scopes and optimization-safe failure predicates.

***

**Standing.** Author-recorded, tier 0. The [[theory/g2_divergence/L4891_two_return_operation_domains/_proof|proof retains every original prefix and domain]].

**Dependency roles.** [[theory/g2_divergence/L4889_original_return_word_price/_index|L4889 supplies the whole-prefix centers and fixed-word valuation price]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_coupled_blocks|research argument]] explains why an actual-source supplier remains open.

## How to verify

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4891_two_return_operation_domains/evidence/main.py

The [[theory/g2_divergence/L4891_two_return_operation_domains/evidence/_index|evidence description]] gives the finite domains and controls.

## Roadmap

The candidate reduction does not force a useful pair on a hypothetical bad
source. Longer compositions and other original-prefix operations remain open.
