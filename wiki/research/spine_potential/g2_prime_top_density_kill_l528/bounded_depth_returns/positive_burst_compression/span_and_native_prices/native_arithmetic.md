---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/span_and_native_prices/native_arithmetic
title: Wide native matrices and complete arithmetic prices
desc: "Collective divided minors, jet obstructions and the unresolved same-anchor specified-odd bound."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-12-28T06:12:29Z
---

# Wide native matrices and complete arithmetic prices

***


Fix one binary word, $C_j=\sum_{a<j}\epsilon_a$, $q=8/9$, and

$$U_{ik}=\binom{i-k}{2}+C_{M+i-k}-C_M,\quad
A(Y)_{ik}=Y^{U_{ik}},\quad1\le i\le n,\ c\le k\le2n.$$

Let $\Lambda=\ker A(q)\cap\mathbb Z^{2n-c+1}$ and
$R_n=9^{n^2+1}2^{16n^2}$. A strict cutoff satisfies
$\epsilon_{M+1-c}\ge\epsilon_{M-c}$. The distinguished coordinate
is $r_{c+n}$. With this coordinate odd, the source consumer keeps the
entire tail nonzero. The problem is its price on the word's own anchors.

## The adaptive formulation

[[theory/models_computation/burst_compression/L11441_adaptive_native_consumers/_index|The one-step anchor choice]]
always gives $c=2$ and strict $M\in\{18n,18n+1\}$. It preserves
the original binary word and source. At cofinally many such anchors the
following two estimates would suffice:

$$g\le C_n:=\prod_{d=1}^{2n}(9^d-8^d),\quad g\text{ odd};
\qquad H(r)\le9^{4n^2},\quad r_{n+2}\text{ odd}.$$

Here $g$ must come from a complete integral polynomial gluing family,
and both inequalities must hold at the same anchor. Their product is
less than $9^{6n^2+n}\le R_n$ for $n\ge24$. This is a proved
conditional implication; [[theory/models_computation/burst_compression/L11446_cofinal_wide_native_price/_index|L11446]] records the simultaneous open input. Alternatively, a paid
rational span of $\Lambda$ is sufficient, by linearity of the source
remainder. None of these cofinal suppliers is established.

The width restriction matters. The strict Thue--Morse window
$n=32,M=576,c=32$ has a primitive rank-one generator exceeding $R_{32}$.
At the same word, order and anchor, $c=2$ has a paid rational span and
a terminal-odd vector with a complete scalar-one polynomial lift.
[[theory/models_computation/burst_compression/L11444_native_cutoff_price_obstruction/_index|The exact failure
and repair]] show that an all-cutoff assertion is false, while leaving
the adaptive wide supplier open.

## Complete division and local multiplicity

For every chosen pivot use the complete adjugate bank
$D_B=\det A_B$, $R_B=\operatorname{adj}(A_B)A_F$, and divide by
$f_B=\gcd(D_B,\text{every entry of }R_B)$ in $\mathbb Z[Y]$.
Retain the maximum degree $L_B$ of all quotients and require
$f_B(q)\ne0$. The scalar is $d_B=9^{L_B}(D_B/f_B)(q)$.
Integer Bezout gluing, with padding $(1-Y)^{L-L_B}$, constructs the
entire image $gr$, where $g=\gcd_Bd_B$ and $L=\max L_B$.
This is [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|complete scalar
gluing]], with the full available factors removed before evaluation.
The coefficient bound is

$$H(T)\le(m-n)H(r)\sum_B|b_B|2^{L-L_B}H_B,$$

where $H_B$ is the exact quotient coefficient height. An expensive
coefficient expression is not dropped merely because its exact image is
small. The saved identity proves that image's actual coordinate height.

[[theory/models_computation/burst_compression/L11445_complete_divided_native_prices/_index|The fixed original
controls]] have scalar gcds one at Thue--Morse orders six and twelve,
and eleven for period 1010010101 at order nine. The last vector has a
matching jet lower bound eleven. The periodic order-twelve examples
0011 and 1010010101 have selected-family gcds $5^3$ and $11^2$.
Their saved four-jet duals prove only one necessary factor of five or
eleven. They do not prove the displayed powers minimal.

For a fixed $r$, write $A(q+T)=\sum A_jT^j$. If a polynomial relation
specializes to $tr$ up to the unit $9^L$, its first $J$ jet equations
have the form $Bv=tb\pmod{p^e}$. A rational row integral on
$[B\mid p^eI]$ and with reduced denominator $p^a$ on $b$ proves
$p^a\mid t$. This is a fixed-vector necessary condition. It neither
bounds a sufficient gluing scalar nor prices the cheapest odd class.

The tested addition of one-column-exchange charts leaves scalar gcds
125 and 121 for the two order-twelve periodic examples. It does not
supply a lower bound on the full image. A next attempt can use higher
jets or integral local module generators, but must convert those local
constraints into a sufficient lift and retain the odd representative's
height. Merely finding the same prime again does not do that.

## Prime support and its exact obstruction

For $c=2$, [[theory/models_computation/burst_compression/L11447_cutoff_two_prime_support/_index|the tested prime-support conjecture]] is: over a finite field of characteristic
$p\ne2,3$, a rank defect at $q=8/9$ implies
$\operatorname{ord}_p(q)\le2n$. The exact finite check computes the
integer maximal-minor gcd after primitive row clearing, strips 2 and 3,
and repeatedly removes its gcd with $C_n$. A remainder of one verifies
all primes without factoring that large gcd.

Every strict local window through $n=6$ passes, as do the stated seeded
samples at $n=7,8,9,10$. This is finite evidence. The missing algebraic
input can be stated without height language: for
$a_h=q^{\binom h2+C_h}$, whose consecutive ratios are
$q^{h+\epsilon_h}$, does a short recurrence across the full strict
rectangular window force $q^d=1$ for some $d\le2n$? The
[[research/models_computation/nine_row_independence_l11447/_index|reported nine-row argument]]
claims a partial restriction at a large cutoff: above that cutoff,
every nine selected rows are independent when the order of $8/9$
exceeds $2n$. That report is author-recorded, awaits independent
mathematical review, and does not prove L11447. Even a full support
theorem would not control prime multiplicities in the complete
divided scalar.

The cutoff-three extension is false by
[[theory/models_computation/burst_compression/L11442_cutoff_three_prime_obstruction/_index|the prime-13
window]]. Its collective polynomial gcd is simple, but exact division
still leaves a necessary prime thirteen for the saved vector. Choosing
cutoff two by shifting the anchor avoids this false extension.
Another tempting repair, selecting one minor with only small-order
cyclotomic factors, is false at
[[theory/models_computation/burst_compression/L11443_single_pivot_support_obstruction/_index|the strict
window 000001100]]. The collective ideal is essential; no special pivot
of the proposed type exists there.

## Finite scope and controls

The evidence reconstructs all complete divided images at strict cutoff-two
windows of orders two through five. It also reconstructs paid ordinary
spans at all strict cutoffs of Thue--Morse orders 6,12,18,24 and period-ten
orders 9,18,24. Neither range extends beyond its declared finite inputs.
The all-cutoff assertion is explicitly false at the larger narrow example.

At $q=8/25$ the two original Thue--Morse controls also have complete
scalar-one images, using full $25^L$ and padding $1-3Y$ with coefficient
factor four. That successful local algebra is not a five-map source
exclusion. Its source leading margin

$$(3/2-\log_2 5)K^2+3K-4\log_2 5
<-\tfrac12(K-3)^2-\tfrac72<0$$

is adverse. The ternary source inequality and one fixed ordinary integer
remain the distinguishing inputs. Polynomial and jet algebra by themselves
are sign-independent.
