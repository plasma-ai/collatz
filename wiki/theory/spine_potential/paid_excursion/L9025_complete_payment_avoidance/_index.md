---
name: theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance
desc: "A computable matching-avoiding code defeats every uniform constant in the two complete payment supplier."
tags: []
sources: []
id: L9025
statement: |
  There is a computable infinite concatenation of 1101 and 1110 and
  a finite constant K such that every nonempty prefix W is live and
  its complete native-three payments from L9019 satisfy
  M_W<=K and max(R_W,O_W)<=K lambda_W. Here R_W includes every
  repeated parity interval with its entire following suffix, and
  O_W includes every pair of equal factors at primitive boundaries
  with the original affine carry difference. The payments depend
  only on W and are valid at every positive integer realizer.
  At length 4n the word has N=2n primitive factors and
  lambda_W=(27/16)^n. Consequently (8/5)^N/max(R_W,O_W) tends
  to infinity along these prefixes. Every prefix has a positive
  integer realizer, so no uniform constant C bounds (8/5)^N by
  C max(R_W,O_W) over all positive live paths. No one ordinary
  positive source for the infinite code is asserted, and the
  supplier containing full distinct ancestry A(z) is not refuted.
status: proved
tier: 0
depends_on: [L9017, L9019]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:35:46Z
---

# theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_proof|_proof]]: Overlapping-factor avoidance pays both complete certificates and yields an all-constant obstruction.

[[theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/evidence/_index|evidence/]]: Exact overlap probabilities, rational tail constants, native admissions and the retained finite matching code.

***

The [proof](_proof.md) avoids all sufficiently long equal factors,
including overlaps. It bounds the original source correction and the
complete suffix payment, so neither term is dropped from the comparison.
This closes the two-payment-only alternative to the
[[research/spine_potential/paid_excursion/paid_ancestry/_index|mixed ancestry supplier]].
It leaves that supplier and the pointwise source price open.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks exact
overlapping-event probabilities, the retained finite code, full native
admission, and the rational constants used by the infinite proof.
The finite code is a separate witness, not a claimed prefix of the
computable infinite construction.

Run `uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/evidence/main.py`.

## Roadmap

The stated obstruction is proved at author standing. The required
ordinary-integer ancestry contribution is studied in
[[research/spine_potential/paid_excursion/paid_ancestry/integer_tail|the native tail analysis]].
