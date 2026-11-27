---
name: theory/models_computation/L11878_binary_hankel_eight_power_bound/_refutation
desc: "A binary Hankel matrix can have determinant exceeding 8 to its order, even on a word with one positive native realizer. Argument."
tags: []
sources: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T16:59:40Z
---

# theory/models_computation/L11878_binary_hankel_eight_power_bound/_refutation

***

Let N=263, and let e_i be1 precisely when i modulo263 is a nonzero
quadratic residue. Take0<=i<=524. The exact finite correlation calculation
has diagonal131 and every nonzero cyclic correlation65. Hence

    H H^T=66 I+65 J.

The eigenvalues are66 with multiplicity262 and66+65*263=131^2 once.
Consequently abs(det H)=131*66^131>8^263, the final comparison being exact
integer arithmetic. The evidence checks every cyclic correlation and the
comparison, not a floating determinant. The word also has a positive native
source in its full residue cylinder; that one1570-bit source is replayed
through all525 guards.

This defeats the stated binary-only determinant bound. It does not refute
a bound on primitive kernel vectors after cancellation, a favorable-scale
statement, or a restriction to a narrower native language. No infinite
ordinary source is supplied by the finite realizer.


## Verification record

Author-recorded argument only. The retained executable evidence checks the stated finite fixtures; no independent or formal verification is claimed.
