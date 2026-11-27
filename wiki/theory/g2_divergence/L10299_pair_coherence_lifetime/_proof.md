---
name: theory/g2_divergence/L10299_pair_coherence_lifetime/_proof
title: "Exact parity coherence lifetime of an integer pair: argument"
desc: "The valuation of a nonzero displacement counts precisely how many native resets preserve endpoint parity agreement."
tags: []
sources: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:53:06Z
---

# Exact parity coherence lifetime of an integer pair: argument

***

If k>=1 the endpoints have equal parity. On their common even branch the
difference is divided by 2; on their common odd branch it is multiplied
by a and divided by 2. Since a is odd, its valuation drops by exactly one
at each reset while parity agrees. After k resets its value is a^o m,
which is odd, so the parities differ. If k=0 they differ immediately.
This proves the assertion by induction, including every integer endpoint
and both signs of c in the statement.

For positive ternary x, the state -1 is fixed. While x is odd,
T(x)+1=3(x+1)/2, so v2(x+1) drops by one; valuation zero is exactly the
even case. This proves the depth assertion. For an injective orbit the
lag displacement is nonzero, so its valuation is finite; ordering the
endpoints first gives the absolute-displacement version.

The shared evidence checks 115200 pairs: all x from 1 through 300,
displacements from 1 through 128, and (a,c)=(3,1),(3,-1),(5,1).
The finite test supplements the induction. No coherence histogram controls
an inverse-Gram weight by this result alone; that implication remains open
in the joint Schur sketch. Integrality is essential to the valuation and
the finite exact separation. Equal states in a cycle are not covered by
the nonzero-displacement assertion.
