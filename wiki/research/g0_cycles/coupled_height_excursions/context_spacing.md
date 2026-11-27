---
name: research/g0_cycles/coupled_height_excursions/context_spacing
desc: "Sparse contexts exclude polynomially bounded relative spread; literal-cut reductions retain the conductor unless they change the cross-difference core."
tags: []
sources: []
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T15:56:48Z
---

# research/g0_cycles/coupled_height_excursions/context_spacing

***

The [minimum argument](minimum_arithmetic.md) leaves ordinary closure at
unbounded A count. Two distinct restrictions on that remainder are useful:
integer context spacing forces a large excursion, and a literal cut cannot
provide a small core merely by shortening its component words. Neither
restriction supplies the [half-cell occupancy implication](half_cell_occupancy.md).

## An unbounded-count consumer from context spacing

Use A(Y)=(531441Y+607537)/131072 and B(Y)=(59049Y+70025)/65536.
For a primitive mixed word let N=m+n be its macro count. Write
W=(6487Y-70025)/288 and K=111031013. The W maps are
(3^12 W+K)/2^17 and 3^10 W/2^16.

[[theory/g0_cycles/L2114_seed_macro_spread/_index|L2114 proves that every positive ordinary closed word has relative spread greater than 1+N^9]],
both in W and, for an ordinary Y source, in Y. It assumes the same
published-source-qualified L328 bound as the recursive-pair consumer.
The W statement also applies to the ordinary cyclic quotient system Q;
it does not require reconstructing integer Y from Q.

The elementary part uses an actual difference of ordinary boundary values.
If two boundaries have the same past block with physical count v_R,
their difference is a nonzero multiple of 3^(v_R). Positive closure
forces n>13m. More than half of the length-7k past blocks have at
most k As, and there are fewer than 18^k such words. Thus

$$N>2\cdot18^k\quad\Longrightarrow\quad
X_{\max}-X_{\min}\ge3^{70k},$$

for X=W or an ordinary Y. The integer minimum and logarithm estimate
give X_min<2^64 N^15. The count floor in L2112 places k at least
25, where exact exponential comparisons imply the ratio bound.
Repeated presentations are reduced before counting N.

This excludes all ordinary words with polynomially bounded relative spread
of the indicated degree, regardless of their grammar, run lengths or
period. The remaining ordinary class has a large range of logarithmic
heights. The argument supplies no upper bound on that range.

## A balanced rational control above the minimum

The two positive integers k,ell in
[the exact control input](../../../theory/g0_cycles/L2114_seed_macro_spread/evidence/assets/balanced_control.json)
give counts

$$m=k+\ell,\qquad n=13k+14\ell,\qquad N=m+n.$$

Define the cyclic run list, without expanding it, by

$$l_i=\lfloor(i+1)n/m\rfloor-\lfloor in/m\rfloor,
\qquad 0\le i<m.$$

Each l_i is 13 or 14. The retained exact arithmetic gives gcd(m,n)=1,
so the A/B word is primitive, and N is odd. Put
alpha=log(3^12/2^17), beta=log(2^16/3^10), and
delta=n beta-m alpha. Rational logarithm enclosures certify
0<delta<1/100. Hence the rational macro fixed point is positive.

For its homogeneous pre-A prefix products

$$P_j=\exp(j\alpha-\beta\lfloor jn/m\rfloor),\qquad
\Lambda=\exp(-\delta),$$

one has Lambda<=P_j<2^16/3^10. With c=K/3^12, variation of
constants gives

$$W_0=\frac{c}{\Lambda^{-1}-1}\sum_{i<m}P_i^{-1},\qquad
W_j=P_j\left(W_0+c\sum_{i<j}P_i^{-1}\right).$$

If delta_- and delta_+ are the retained strict lower and upper bounds,
these formulas imply

$$W_{\min,\mathrm{preA}}>
\frac{K\,3^{10}m}{4\cdot3^{12}2^{16}\delta_+}>3^{140},$$

and the pre-A relative spread is at most
(2^16/3^10) exp(2delta)<2. Each A increases W by a factor less
than five at these values, while each B decreases it. The full macro
relative spread is therefore below ten, also in the positive affine Y
coordinate. This control passes the ordinary minimum inequality but
fails the new relative spread conclusion.

Its missing ordinary integrality is certified without L328. Choose the
largest k_* with 2·18^(k_*)<N. The same rational enclosures give

$$W_{\max}<\frac{40Km}{3^{12}\delta_-}<3^{70k_*}.$$

If W were ordinary, the elementary context spacing alone would contradict
this upper bound. The [evidence](../../../theory/g0_cycles/L2114_seed_macro_spread/evidence/_index.md)
checks the exact compressed inequalities, with no expansion of the word.
The [two-return construction](two_run_macros.md) retains integer U through these
macros, but its unit S is not ordinary. Nothing here produces an ordinary
unit-forcing source.

The grouped arrangement (AB^13)^k(AB^14)^ell with the same counts
has a different role. Its expanding part multiplies Y by more than
(3^142/2^225)^k, and the exact logarithm enclosure puts this above
N^9. It therefore refutes an upper-spread supplier based only on the
rational closure, the large minimum and the macro data. Ordinary unit
closure is still missing from that control. L2109's separate recursive
consumer conditionally excludes its family.

## What shorter seed reduction must change

For a literal split P,Q of an ordinary closed Y orbit write
P(Y)=(pY+c)/q, Q(Y)=(sY+b)/r and D=qr-ps. Its actual boundary
equations give

$$\kappa(P,Q)=c(r-s)-b(q-p)=D(Y_j-Y_0).$$

If kappa is nonzero, D divides its positive 2/3-free core J.
[[theory/g0_cycles/L2115_literal_cut_core_obstruction/_index|L2115 proves that all four reverse concatenation moves preserve this obstruction]].
When the reduced combined physical count v0 is at least sixty, the
criterion

$$3^{2v_0}>720^2J^2v_0^{30}$$

cannot hold under the same qualified L328 premise. The second, stated
criterion in that claim also fails on its specified count range. Taking
more complete traversals does not fix this. These conclusions do not
require the original cell to be near the critical slope.

This is not a logical circularity objection to an independent contradiction
proof. On the ordinary-source domain, deriving a cut satisfying the
criterion from additional source structure would contradict the displayed
lower bound and validly exclude that source. The cut-existence requirement
is therefore target-equivalent on this domain, rather than a proved weaker
supplier. Assuming the original source already nonintegral in order to
apply a criterion would be a different, circular step.

Power extraction has a different effect: removing U^k or V^ell divides
the cross-difference by geometric factors coprime to six. It can change
the core and lies outside the obstruction. The complete reverse concatenation
tests and the successful core-changing power control are
retained with L2115.

## Remaining argument

For the A/B family the unbounded ordinary remainder must satisfy both
the count floor and the large-spread conclusion. Removing common block
context at literal cuts cannot by itself supply the small-core consumer.
A useful reduction must exploit the large excursion to change the core
by a controlled factor, or exclude that excursion using additional
ordinary arithmetic. No theorem supplying either operation for every source
is proved.

The grouped control is the first test for this replacement: it has the
required large spread and an available power extraction, and the
recursive-pair consumer treats it. The implication from arbitrary large
ordinary excursions to such a reduction is open. No extrapolation from
the grouped control is made. Independently, arbitrary source seed
intervals still need not be A or B, and the original half-cell selector
remains open.

The [separated-context repair](excursion_reductions.md) treats a further
large-excursion class without consecutive powers. Comparing two actual
rotated ordinary closures excludes a repeated block whose physical weight
is at least v/50. A compressed rational control with no fourth power
containing A has such a block. The remaining ordinary class has large
spread and no repeated context of that size; no global ordering or
decreasing swap selection is known for it.
