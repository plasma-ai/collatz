---
name: theory/models_computation/L9499_sparse_growth_countermodels
title: "Sparse matrix growth classification countermodels"
desc: "Nonmortal resetting products and rare exponential excursions refute two unrestricted implications."
tags: []
sources: []
id: "L9499"
statement: "Strong connectivity of union support together with zero rows does not force a nonnegative integer matrix family to have a zero word product or a positive word product: (2,2;0,0) and (0,0;2,2) have neither. Separately, a proper canonical base-six nonnegative integer matrix readout with zero uniform mean log-norm rate need not have polynomial growth in word length: h(w)=length(w)+2^r, where r is the terminal run of digit 1, is a counterexample. Neither construction is asserted to pay Collatz edges."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Sparse matrix growth classification countermodels

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9499_sparse_growth_countermodels/_proof|_proof]]: A typical growth exponent does not classify all finite-word behaviour.

***

**Statement.** Strong connectivity of union support together with zero rows does not force a nonnegative integer matrix family to have a zero word product or a positive word product: (2,2;0,0) and (0,0;2,2) have neither. Separately, a proper canonical base-six nonnegative integer matrix readout with zero uniform mean log-norm rate need not have polynomial growth in word length: h(w)=length(w)+2^r, where r is the terminal run of digit 1, is a counterexample. Neither construction is asserted to pay Collatz edges.

**Standing.** Author-recorded, tier 0. No independent adversarial review or formal verification is claimed.

The [proof](_proof.md) is an exposed exact computation for every word length. The second readout fails 14->7. These examples do not refute a theorem additionally conditioned on universal payment.

## Roadmap

The stated result is closed at author standing; its explicitly excluded extensions remain open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
