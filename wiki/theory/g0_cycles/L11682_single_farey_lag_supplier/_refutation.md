---
name: theory/g0_cycles/L11682_single_farey_lag_supplier/_refutation
desc: "One Farey-inverse lag does not supply a small reduced phase difference even under the retained numerical source floors."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11682_single_farey_lag_supplier/_refutation

***

Use the exact block-256 word in
`wiki/research/g0_cycles/nonaffine_words/phase_admission/evidence/assets/binary_15601_block256.json`.
It has counts (15601,24727), is primitive and binary, and its normalized
native minimum has floor 1062152. Its native forcing d has 24709 bits.

The Farey-inverse lag is ell=665 because 24727*665-15601*1054=1.
The evidence reconstructs every phase and computes core6(X_(i+665)-X_i)
for all 15601 phases. Every one is at least d. Thus even the version
allowing every actual 665-block sum fails. If the sum is additionally
required to be 1054, there are 1621 eligible phases and their minimum
core has 24712 bits, also larger than d.

The nearby-lag repair is concrete. Phases 5577 and 8902 are separated by
3325 letters of sum 5270, with 24727*3325-15601*5270=5. Their difference
has v2=26, v3=0 and a 24706-bit core, strictly below the 24709-bit d.
The full-divisor quotient is checked at the source-dependent clock window.
This demonstrates failure of the one-lag selector without failure of the
broader phase certificate. No fixed bound on the number of required lags
is inferred from this witness.
