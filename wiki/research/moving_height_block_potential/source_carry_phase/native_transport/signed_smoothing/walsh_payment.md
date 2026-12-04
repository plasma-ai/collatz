---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment
desc: |
  A precise square-root bound for every actual label's Walsh coefficients would pay the native p reveal debt for all heights at least4200.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/walsh_payment

***

[[theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment/_proof|The proof page of L12658]] states and proves the conditional theorem: at any h>=4200, if every actual label l and nonempty T satisfy the bound (W), F_l(T)^2<=4h n_l, then P_p<L_p. The hypothesis W remains open.

## Scope and verification

Complete exact W tests cover h12,14,16 with populations311,1159,5118,
label counts21,30,40, and maximum H18,22,25. Every nonempty character
is included, either by an exact full transform or the implication
n_l<=4h =>F_l(T)^2<=n_l^2<=4hn_l. These are finite tests only.

A small-height failure of the absolute Walsh cost to fit L_p would not
refute this eventual conditional implication. Fitted label sizes and
independent-sign calibrations do not establish W. The required input
is a deterministic character estimate on the actual original population.
The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/band_transfer|exact source-multiplicity transfer]]
retains the original height guards through state merging. Its suffix and
small-carry counterexamples rule out the stated simplified top-bit transfers;
its signed interval-count estimate remains open.
The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|evidence entry point]]
checks the exact constants and stated finite domains. The theorem and
finite checks have author standing only.
