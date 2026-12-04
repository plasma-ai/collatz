---
name: theory/models_computation/annular_gluing/L9302_mixed_motif_clock
title: "Source clock for mixed 12 and 1122 words"
desc: "An open integer-source bound for arbitrary concatenations of two commensurate native valuation motifs."
tags: []
sources: []
id: L9302
statement: "For every positive odd integer p>1 whose native odd 3n+1 orbit starts with a nonempty concatenation w of the valuation motifs f=(1,2) and g=(1,1,2,2), let h be the number of f motifs plus twice the number of g motifs. Then p+5>=2^h."
status: open
depends_on: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:12:59Z
---

# Source clock for mixed 12 and 1122 words

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/evidence/_index|evidence/]]: Exact retained checks with the finite domain and conditional scope stated on the owning claim.

***

Call the statement MC2. Every motif and every prefix belongs to the one
actual original p. The word has 2h odd steps and total valuation 3h;
the number and order of changes between motifs are unrestricted.

Write Y=p+5. If J is the set of starting weights of g motifs, then J is
a nonadjacent subset of {0,...,h-2}. With

\[
P_J=\sum_{j\in J}8^j9^{h-j-2},\qquad M=2\,8^h,
\]

the native cylinder is exactly Y=12P_J*9^(-h) modulo M. Thus MC2 says
that the least integer Y>5 in this even residue class is at least 2^h.
Larger representatives preserve the inequality. This is an exact finite-word
reformulation, not permission to replace the original after a change.

[[theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/_index|L9303]]
equates this bound with a bounded-height lattice vector whose dividend cannot
vanish. That equivalence leaves the arithmetic exclusion open.
[[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_index|L9305]]
proves MC2 for all words of weight at most 84 and for every initial mixed
word from p+5<2^84. Neither finite statement settles this card.

[[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_index|L9304]]
consumes MC2 to pay one stopped mixed path, including its first incompatible
edge. Arbitrary continuation and an unfinished climb beyond that edge remain
outside its scope. No implication from MC2 alone to the Collatz conjecture,
or strict keystone status, is asserted.

## Standing and verification

Open; no tier. Fixed-height reconstruction passes all 196416 words of
weight at most 24 and ten specified aperiodic words through weight 768.
These are finite construction tests. Positive rational sources do not obey
the claim: 5267/585 follows f^4 but its shifted value is less than 16.

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9302_mixed_motif_clock/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]]
states exact coverage and limitations.

## Roadmap

The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|mixed-motif construction]]
gives the failed comparison rules, signed repair and exact lattice updates.
The next open step is to construct a short vector away from the positive
integer source direction uniformly in the nonadjacent set J.
