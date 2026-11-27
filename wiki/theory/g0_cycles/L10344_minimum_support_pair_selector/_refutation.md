---
name: theory/g0_cycles/L10344_minimum_support_pair_selector/_refutation
desc: A positive unit rational cycle refutes choosing a subunit pair only among rotations with minimum prefix disagreement.
tags: []
sources: []
created: '2026-10-29T22:30:00Z'
updated: '2026-10-29T22:30:00Z'
---

# theory/g0_cycles/L10344_minimum_support_pair_selector/_refutation

***

The exponent word (1,1,2,1,1,1,3,1,1,4) has K=10,E=16,D=6487.
Its distinct positive unit rational vertices all exceed one, and its
reduced denominator is 499; it is the normalization of the offset-499
cycle through 6853. Exact reconstruction gives mu=3 and seven pairs
attaining mu. The least core_6(N_i-N_j)/D among them is 683/499>1.
Thus none supplies the proposed certificate.

The pair (4,7), using zero-based positions, has seven prefix disagreements
and numerator difference 33696. Its normalized core is 1/499<1.
Longer support can supply arithmetic cancellation even when every
minimum-support pair fails. This example is rational, not an ordinary
integer countercycle, and refutes only the stated pair selector.

The evidence retains the word as an exact input and reconstructs every
rotation and every pair from it. Integer and signed-offset controls
retain their native row equations; normalizing their offsets is not an
integer-cycle premise.
