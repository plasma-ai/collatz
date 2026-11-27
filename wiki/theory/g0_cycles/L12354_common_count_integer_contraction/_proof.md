---
name: theory/g0_cycles/L12354_common_count_integer_contraction/_proof
desc: "A common-count narrow numerator band forces every macro boundary to coincide at unit forcing."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12354_common_count_integer_contraction/_proof

***

## Complete-cycle extremal bound

At each block boundary,
$XB_{i+1}=YB_i+cn_i$ with $n_{\min}\le n_i\le n_{\max}$.
At a maximum boundary its predecessor is no larger, so
$(X-Y)\max B_i\le cn_{\max}$; at a minimum its predecessor is no smaller,
so $(X-Y)\min B_i\ge cn_{\min}$. Every boundary therefore lies in the
stated interval. Subtracting $XB_i$ in the row identity gives

$$
|B_{i+1}-B_i|=\frac{|cn_i-(X-Y)B_i|}{X}
\le\frac{c(n_{\max}-n_{\min})}{X}.                         \tag{1}
$$

This uses the extrema of one complete cycle. It is not a bound for an open
integer path or independently chosen block fixed points.

At actual $c=1$, boundaries are odd integers, so their differences are even.
When $n_{\max}-n_{\min}<2X$, (1) makes every difference zero. Every block is
then an actual return. For at least two blocks, primitive reduction has
length at most $k$ and positive excess at most $a-k$, strictly below the
displayed total excess. This is a strict original-rank step; it does not
require the target to belong to the source language.

## The two explicit blocks

For the stated words $k=17,a=27$, $X=134217728$, $Y=129140163$ and
$D_0=5077565$. Their numerators are
$n_0=330667235$, $n_1=339170291$, with
$n_1-n_0=8503056<2X$. Each individual block would have to return at its
fixed point $n_i/D_0$ at unit forcing. But

$$
65<\frac{n_0}{D_0}<66<\frac{n_1}{D_0}<67.
$$

Neither is integral. This excludes every nonempty arbitrary mixture of the
two blocks, including single blocks and repeated presentations.

For the word of $2pq$ blocks, choose $W$ at positions $j=0$ modulo $2p$
or $j=1$ modulo $2q$, and $V$ elsewhere. The two supports are disjoint.
Summing their geometric contributions to the complete numerator gives the
normalized initial state

$$
x=\frac{n_0}{X-Y}+8503056
\left(\frac{Y^{2p-1}}{X^{2p}-Y^{2p}}+
      \frac{XY^{2q-2}}{X^{2q}-Y^{2q}}\right).
$$

Both corrections decrease when their index increases, since
$Y^{r-1}/(X^r-Y^r)=Y^{-1}/((X/Y)^r-1)$.
For $p,q\ge2$, exact rational comparison gives

$$
65<\frac{931457}{14303}<x
\le\frac{11613175915454313742295819}{176148753464665372513445}<66.
$$

This separately excludes the two-mask family at actual $c=1$.
The bound can use $p=q=2$ without claiming that pair is an admitted
coprime mask.

## Controls and missing coverage

Positive unit three enters both the literal numerator constants and actual
odd integer spacing with $c=1$. Native sources with $c>1$ have nonzero
boundary differences and survive. Generic rounding remains true for other
odd integer maps; applying it still requires its actual complete-source
band. No such band is asserted for the $3x-1$ or $5x+1$ controls. Negative
$3x+1$ cycles violate the positivity used for the least-source argument.
Positive one is outside these templates and remains the $A=2K$ boundary.

For a macro edge from $Z$ to $Y$ reset to $W$, its complete row is
$2^aW=3^kZ+cN-2^a(Y-W)$. Here choosing $W=Z$ at a source boundary supplies
a proved sub-two self-edge of excess ten. For a source with at least two
blocks it is strict. This is the restricted supplier inside the conditional
near-transition consumer. No decomposition of an arbitrary binary or
nonbinary ordinary source into such a band has been proved.
