---
name: theory/spine_potential/L10515_periodic_hankel_last_minimum/_proof
title: "Exact last minimum of a periodic Hankel kernel"
desc: "Exact last minimum of a periodic Hankel kernel."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact last minimum of a periodic Hankel kernel

Fold coefficients modulo $X^r-1$: $a_i=c_i+c_{i+r}$ for $i<r-1$,
and $a_{r-1}=c_{r-1}$. Fitting the $s$ rows means exactly that $a$
is in the kernel of the first $r-1$ rows of $C$. Every integral point
on its rational line is $kg$, with $k\in\mathbb Z$, because $g$ is primitive.

The folding kernel has independent height-one vectors
$X^i(X^r-1)$ for $0\le i<r-1$. Every full independent set in $K$
contains a vector folding to a nonzero $kg$. Its singleton coordinate
has magnitude at least $|g_{r-1}|$, and its paired coordinates require
height at least $\lceil|g_i|/2\rceil$. Conversely split each $g_i$,
$i<r-1$, into its floor and ceiling halves at the two available coordinates,
and leave the singleton $g_{r-1}$. This lift and the period vectors
give a full independent set meeting the stated maximum. Integral nonzero
vectors have height at least one, proving every minimum asserted.

The second matrix contains $C$ in its first $r$ rows and has $r=s+1$
columns. It has full column rank. Thus these are non-excess scales.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.
