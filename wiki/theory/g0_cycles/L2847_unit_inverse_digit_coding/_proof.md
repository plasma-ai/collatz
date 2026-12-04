---
name: theory/g0_cycles/L2847_unit_inverse_digit_coding/_proof
desc: "Unit inverse digits encode canonical endpoints exactly and give a positive half-displacement energy on every primitive ordinary full source."
tags: []
sources: []
created: 2026-10-27T18:18:52Z
updated: 2026-10-27T18:18:52Z
---

# theory/g0_cycles/L2847_unit_inverse_digit_coding/_proof

***

At an inverse insertion $L$ is a power of two, so $2^bL$ is
invertible modulo odd $m$ and exactly one digit $j$ works. Since
$1\le r+Lj\le mL-1$ and $b\ge1$, either sign of $d$ gives

$$0<\frac{2^b(r+Lj)-d}{m}<2^bL.$$

The raw integer is odd. Its first forward step has exact exponent $b$
and lands at $r+Lj$, an odd input in the old itinerary class. If $k$
letters have already been inserted, the old affine path sends the
increment $Lj$ to $2m^k j$. Hence its endpoint changes from $R$ to
$R+2m^k j$. Starting at $R=1$ proves

$$R=1+2\sum_{k=0}^{n-1}m^k j_k,\qquad 0<R<2m^n.$$

These are the base-$m$ digits of $(R-1)/2$. The affine path sends
an input increment $2^{K+1}\kappa$ to $2m^n\kappa$.
This proves the translated formula and its quotient statement.

For the cyclic assertion,
[[theory/g0_cycles/L2843_even_even_zero_full_carries/_index|L2843 makes each ordinary full-cycle value equal its canonical residue]].
Full closure identifies its endpoint with that same value. Thus row $i$
is exactly the $2t$-digit ternary expansion of $(x_i-1)/2$, with zero
padding. Equality of opposite rows is equivalent to $x_i=x_{i+t}$.
Determinism of the odd map then forces $w=vv$. Conversely, a repeated
word describes the same rational fixed point as its half word; if its
full cycle is ordinary, the half return is at that same integer.
Thus its opposite rows agree. A sum of squares vanishes exactly when
all its terms do. Pairing $i$ and $i+t$ proves evenness, and cyclic
reindexing proves rotation invariance.

This uses a connected ordinary unit cycle and its actual closed seam.
The coding lemma alone holds on open ordinary paths and transports to
$3x-1$ and $5x+1$; it cannot exclude their cycles. For general forcing,
an inverse addition $u$ changes the endpoint increment to
$2m^k(j+mu)$. Ordinary base-$m$ recoding then loses the addition data.

A positive source energy is not yet a target-forcing count. Half swap
preserves $W$ and every fixed word has $W=0$. All its positive terms
can therefore come from free two-element orbits. The ambient full-cell
sum of $1+W$ is congruent modulo two to the number of ordinary half
words. This is only the usual fixed-orbit parity relation. The primitive
source subset has no fixed words by definition and must not be identified
with the target set.
