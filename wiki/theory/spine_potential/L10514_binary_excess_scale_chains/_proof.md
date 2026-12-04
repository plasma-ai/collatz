---
name: theory/spine_potential/L10514_binary_excess_scale_chains/_proof
title: "Chains of Hankel excess scales force periodicity"
desc: "Chains of Hankel excess scales force periodicity."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Chains of Hankel excess scales force periodicity

Write $F(z)=\sum_{j\ge0}e_jz^j$. A nonzero kernel vector at scale $s$
gives polynomials $B_s\ne0,A_s$ with $\deg B_s\le s$, $\deg A_s<s$,
and $B_sF-A_s=0\pmod {z^{3s}}$. This follows by reversing the kernel
coefficients and taking the initial part of the product.

For $s<s'\le2s$, $A_sB_{s'}-A_{s'}B_s$ has order at least $3s$ and
degree at most $s+s'-1<3s$, so it vanishes identically. The rational
functions therefore coincide along the chain. Cancellation at zero can
lose $\operatorname{ord}_0 B_s\le s$ orders; the reduced approximation
still has accuracy at least $2s$. Hence along an unbounded chain $F$
equals one rational function. Its denominator has nonzero constant after
cancellation. The resulting recurrence determines the next binary digit
from a fixed finite block. There are finitely many blocks, so eventual
periodicity follows.

If the excess scales are finite, the final conclusion is immediate. If
they are unbounded and all sufficiently late consecutive ones have ratio
at most two, they form a forbidden chain. Otherwise a consecutive pair
$s<s'$ with $s'>2s$ gives the empty interval $(s,2s]$.

The intervals need not start at powers of two. Raw excess is not an
ordinary normalized Pade assertion of order $3s$: at $s=2$ the word
$000001$ has excess and $B=z,A=0$ works to order six, whereas
$F-A/B$ starts in degree five. The order loss above is essential.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.
