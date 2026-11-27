---
name: theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_proof
desc: "Exact full-U positive-triple obstruction, the complete finite decision, and its mixed all-root repair."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# theory/g0_cycles/L2728_full_u_positive_triple_obstruction/_proof

***

## Source and integrality scope

For a positive exponent word $w$ of length $n$, put

$$
\rho(w)=\sum_{i=0}^{n-1}3^{n-1-i}2^{w_0+\cdots+w_{i-1}},
\qquad x_i=\frac{\rho(\operatorname{rot}_i w)}{2^{\sum w}-3^n}.
$$

Direct substitution gives $2^{w_i}x_{i+1}=3x_i+1$. The evidence
evaluates these sums separately at every rotation of the retained word.
It checks its least period, totals, positive band, both lifted conductors,
and absolute heights. The exact minimum is

$$
\min_i x_i=
\frac{3578999951926363639402128982540163585609}
{30850002954640544008749537869623167415},
\qquad 116<\min_i x_i<117.
$$

The denominator is $D=2^{130}-3^{82}$. Every physical phase has this
reduced denominator, every U phase is an integer, and no S phase is an
integer. This is a positive rational unit cycle, not an ordinary cycle.
Its explicit U-path construction is recorded as an application of
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|the block-conductor lemma]];
the finite proof here uses only the literal word and independently checks
all required properties.

For nonzero rational $z$, removing its full 2- and 3-parts gives
$H_6(z)=|z||z|_2|z|_3$. A nonzero element of $\mathbb Z[1/6]$
has $H_6\ge1$. For an ordinary source a nonzero fully normalized form
has integer value. This is the cut consumer; rational full-U closure
alone does not supply it.

## Complete positive-family minimum

All exponents are odd. Reducing the literal recurrence modulo 3 in the
localization with denominator prime to 3 gives $x_i\equiv-1\pmod3$.
Consequently

$$
2x_i+x_j+x_k\equiv-4\equiv-1\pmod3.
$$

Write $R_i=Dx_i\in\mathbb Z_{>0}$. The evidence examines every i
and every unordered pair $j\le k$, including repeats, exactly
$164\cdot164\cdot165/2=2218920$ presentations. For each it evaluates
$Z=2R_i+R_j+R_k$, checks $3\nmid Z$, and removes its full 2-part.
The minimum is

$$
\min_{i,j,k}H_6(2x_i+x_j+x_k)
=\frac{42777368376730355897641146245439327763}{D}>1.
$$

The displayed minimum occurs at $(109,121,129)$, where $v_2(Z)=19$.
Thus no partial normalization of this same positive family can be strict
at the actual source. Changing roots or subdividing root intervals cannot
repair a form whose complete norm there is at least one.

As a separate finite decision, a strict positive form has a smooth
divisor $Q$ with $Z/D<Q\le3Z/D$: multiply the prime factors of its
full smooth part until first exceeding $Z/D$. Every such Q lies in
$(4\min R/D,12\max R/D]$. For each Q retain the smallest pair sum
in every residue, then query $-2R_i$. Replacing a pair by this least pair
preserves divisibility and lowers its positive value. The evidence runs
this complete method too and obtains no strict form. In the all-odd case
only powers of two need be scanned, with upper endpoint $8\max R/D$.

## All-root mixed repair

At a candidate minimum root r, write every literal phase as
$x_i=\lambda_{ri}m+\beta_{ri}$ with $m=x_r$.
These coefficients are obtained by iterating the actual exponent word;
$\lambda_{ri}>0$ and $\beta_{ri}\ge0$. Put $n=164$, $s=260$,
let B be the least positive integer with $(3B+1)^n<2^sB^n$, and define

$$
\epsilon=\frac{2^s-3^n}{2^s+3^n},\qquad
C_r=\sum_i\min(1,\lambda_{ri}^{-1}),\qquad
U_r=\min\left(B,\frac{C_r}{6\epsilon},
\frac{\beta_{ri}}{1-\lambda_{ri}}\;:\;\lambda_{ri}<1\right).
$$

The minimum inequalities give the last bounds. The product identity gives
$\log(2^s/3^n)<C_r/(3m)$, while
$\log R>2(R-1)/(R+1)$ for $R>1$, yielding the middle bound.
Only roots with $U_r<3$ are pruned. An ordinary nonfixed positive source
would have minimum at least three, so its actual root survives.

For a normalized form $z=A m+B'$, its magnitude on the enlarged interval
is bounded by $U_r|A|+|B'|$. The three forms on the card are

$$
\frac{9x_{48}-S_{55}}{2^{17}},\qquad
\frac{9x_{48}-S_{54}}{2^{18}},\qquad
\frac{S_{54}-9x_{103}}{2^{18}},
$$

where $S_{55}=x_{55}+16x_{137}$ and
$S_{54}=x_{54}+16x_{136}$. The evidence checks that each is nonzero,
fully smooth-normalized, and has norm below one. It reconstructs all
164 candidate root intervals, finds exactly the six on the card, retains
the actual minimum at 136, and verifies the bound $3/1000$ for the best
of the three forms at every surviving root. No other root is discarded.

The first mixed real-norm hit in a discovery search need not have a
strict paired bound. The three retained forms are selected and checked
for that stronger requirement. Same-type differences also fire on this
input. The result refutes only positive $(2,1,1)$ supply from full U,
not the mixed union and not selection using ordinary S as well.

Native positive integer cycles for $3x-1$ and $5x+1$ retain the
nonzero norm lower bound; the evidence checks their positive triples
with their native smooth primes. Their absent primitive even-even
antecedents are not claimed as sign or multiplier separation. No
ordinary competing cycle is admitted, and leastness is not used.
