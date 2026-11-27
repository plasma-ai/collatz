---
name: theory/g1_tower/L10780_repunit_coefficient_complexity/_proof
desc: |
  Fixed prime support or bounded signed binary complexity of the repunit coefficient permits only finitely many large-depth candidates.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10780_repunit_coefficient_complexity/_proof

***

Use the notation and exact candidate conditions of
[[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778]]. From
[[theory/g1_tower/L10779_repunit_coefficient_height/_proof|the coefficient
bounds]], at $d\ge\max(512,2h)$ one has

$$3\nmid v,\quad e<du,\quad du-k>du/2,\quad u<e/64,\quad
v<2^{e+u+1}. \tag{1}$$

These inequalities suffice; the exponential lower bound itself is not
needed. If infinitely many parameter tuples existed, $e$ would be
unbounded: for bounded $e$, $du<4e$, $2h\le d$, and the upper bound on $v$
leave only finitely many choices. Pass to a sequence with $e\to\infty$ and
fixed signs $s,s_1,s_2$, which is possible because there are finitely many
sign choices.

## Published premise and normalization

The premise is
[[../library/levin_2019_gcd_vojta_blowups/_index|Levin (2019), Theorem 2.6]],
read with the absolute values of section 2.3 in the primary transcription.
Its proof is consumed as published. We use only the field $\mathbb Q$,
with $|p|_p=p^{-1}$ and the usual real absolute value.
For a primitive integer vector $\mathbf x$ containing a coordinate $1$,
write $\mathcal H=\max_i|x_i|$. Fix a finite place set containing infinity
and independent rational forms $L_{i,w}$ at each place. If

$$\prod_w\prod_i |L_{i,w}(\mathbf x)|_w<\mathcal H^{-\epsilon}, \tag{2}$$

then, apart from finitely many bounded-height points, the vector lies in a
finite union of proper rational subspaces. Indeed all finite local maximum
norms are one, so the left side of the theorem's logarithmic inequality is
$N\ln\mathcal H$ minus the logarithm of this product. Use a smaller positive
$\epsilon$ in that theorem to absorb its bounded term. Every place, form and
dimension must be fixed before invoking this consequence.

## A fixed finite prime set for the coefficient

Fix a finite prime set $\mathcal P$ containing every prime divisor of $v$.
Remove three, which does not divide $v$, and include two. Put

$$\mathbf x=(2vH_0^2,H_0,1).$$

At infinity and primes in $\mathcal P\cup\{2\}$ use the three coordinate
forms. At three use $x_1-sx_2+s_2x_3,x_2,x_3$. Each system is linearly
independent and all forms are fixed. The coordinate product over infinity
and $\mathcal P\cup\{2\}$ equals one by the product formula, since each
coordinate is a unit away from these places. The other two coordinates
are three-adic units, so the total product is

$$3^{-v_3(F_v(H_0))}\le3^{-(du-k)}.$$

By (1),

$$\ln\mathcal H<(3e+u+2)\ln2<4e,\qquad
(du-k)\ln3>e/2.$$

Thus the product is less than $\mathcal H^{-1/8}$, and (2) confines the
sequence to finitely many proper subspaces. Each is contained in a rational
hyperplane. None can contain infinitely many of these vectors with
$e\to\infty$: in a fixed nonzero relation

$$a(2vH_0^2)+bH_0+c=0,$$

if $a\ne0$, the quadratic term dominates since $v\ge1$; if $a=0$ and
$b\ne0$, the relation fixes $H_0$; and if $a=b=0$ it is impossible.
This contradicts the proposed sequence. Finiteness follows, without an
effective bound or uniformity in $\mathcal P$.

## A fixed number of signed binary terms

Fix $r$. Suppose $v=\sum_{j=1}^{r'}\epsilon_j2^{f_j}>0$, where
$r'\le r$, the nonnegative integers $f_j$ are distinct and
$\epsilon_j\in\{-1,1\}$. The largest term must be positive. If its
exponent is $f$, subtracting at most $r-1$ distinct smaller powers leaves
at least $2^{f-r+1}$. Hence (1) gives $f<e+u+r$.

Assume an infinite sequence. Pass to a subsequence with fixed term count
and signs; then pass further until every gap between successive ordered
exponents is either a fixed integer or tends to infinity. Group terms
separated by fixed gaps. Each group is a fixed nonzero integer coefficient
times one power of two: distinct signed powers cannot sum to zero, because
the largest exceeds the sum of all distinct smaller powers. The exponents
of consecutive groups have gaps tending to infinity.

With these fixed coefficients the exact divisible expression has the form

$$F_v(H_0)=\sum_j c_j2^{2e+1+f_j}-s2^e+s_2.$$

The gaps from these exponents to $e$, and from $e$ to zero, also tend to
infinity. Use as coordinates precisely these powers of two, including
$2^e$ and $1$. At infinity and two use coordinate forms; at three use the
displayed fixed linear form and all coordinate forms except one whose
coefficient in it is nonzero. This is a fixed independent system, in a
fixed dimension, over $\mathbb Q$. Its local product again equals
$3^{-v_3(F_v(H_0))}$. The logarithmic height is at most
$(3e+u+r+1)\ln2<4e$ eventually, so (2) applies as before.

A nonzero fixed rational relation cannot hold infinitely often for these
coordinates. Divide it by the largest power with nonzero coefficient.
Every other term tends to zero because all successive exponent gaps tend
to infinity, leaving a nonzero constant equal to zero. Thus no exceptional
hyperplane contains the sequence. This contradiction proves the asserted
finiteness for fixed $r$.

For a fixed positive denominator $b$, clear it in the expression for $v$
and in the divisible linear form, and include its primes in the fixed
places. The exponent bound changes by the fixed additive constant
$\log_2 b$; the local product changes by at most a fixed multiplicative
factor. These constants are absorbed by the strict height exponent as
above. The same subsequence and exceptional-subspace argument applies.

The field stays $\mathbb Q$ in both proofs. For signed terms the dimension
and coefficients become fixed only after the stated subsequence and grouping
steps. Nothing here applies uniformly to growing signed complexity, growing
prime support or changing denominators. Those possibilities remain part of
the open arithmetic selection, followed separately by the full decoder.
