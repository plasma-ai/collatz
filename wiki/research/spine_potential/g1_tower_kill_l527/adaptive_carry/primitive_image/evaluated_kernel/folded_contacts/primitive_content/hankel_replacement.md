---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/hankel_replacement
desc: A polynomial replacement passes the slope-six product threshold; bounded-defect cancellation and arbitrary-H1 selection remain open.
tags: []
sources: []
created: 2026-10-28T09:00:54Z
updated: 2026-10-28T16:27:49Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/hankel_replacement

The target remains L527. A short affine kernel direction is one possible
certificate; a polynomial of growing degree is another, provided its degree,
complete original-source coefficients, nonzero value and prefix cost are paid.
The two certificate spaces are not identified.

## End-to-end sketch and standing

Suppose one positive integer has a divergent H1 orbit. Retain the complete
original prefix, every deep run, and every shallow or even gap. The existing
grouping and occurrence results do not give a height estimate. One would need
polynomials $P_j$ in that same original integer, of degrees $r_j$, for which

$$
P_j(M)\ne0,\qquad
\frac{v_2(P_j(M))-\log_2\|P_j\|_1}{r_j}\longrightarrow\infty.
$$

The integer ceiling $|P_j(M)|\le\|P_j\|_1\max(1,M)^{r_j}$ would
then contradict this supplier. Removing full content preserves or improves
the gain: binary content shortens the precision and height equally; odd
content improves the height. The unchanged affine supplier remains an
alternative. Neither universal supplier is proved.

[[theory/g1_tower/L3968_mixed_gap_hankel_certificates/_index|L3968 proves a fully paid polynomial supplier for the complete slope-six mixed-gap word]].
It uses the original series with
$q=2^{11}/3^9$, $z_0=2^{39}/3^{28}$ and $z_1=(32/27)z_0$.
For degree $2n$, its raw integer polynomial has exact valuation
$77n^3+(195n^2-115n)/2$ and norm at most
$(2n)!28^{2n}3^{48n^3+34n^2-43n+7}$.
The inequality $3^{48}<2^{77}$ closes this formal-word case even
before the additional observed odd content is used. The full fixed prefix
cost is linear in the degree and is retained.

This proof is author-recorded. It excludes one formal H1 family, including
its positive rational realizers. It does not supply an affine lift, a norm
comparison with the complete circuit quotient, or arbitrary-H1 selection.
The
[[../library/rochev_2011_q_series_linear_independence/theorem_1_1|published finite-place Hankel theorem]]
is broader context for this mechanism, at its library-recorded reading
standing. L3968 imports no theorem from that paper.

## What the product threshold does and does not show

For the two-component rectangular product with integer $h\ge1$, let
$\kappa=h+5$, $\lambda=h+3$, $\beta_0=h+22$,
$\beta_1=h+25$, $m\ge2n$ and $k_0=m+n+1$. At $d_0=7,n_0=5$ its
exact least pair denominator is $3^{D_{n,m}}$, where

$$
D_{n,m}=\lambda\left[\binom m2+n(n+1)\right]
          +\beta_1m-3n+22.
$$

In the sum for its numerator the terminal term is uniquely dominant at
three. When the selected factors are ordered by their three-denominator
exponent, the increase in the exponent after adjoining the next factor is
$\lambda(r-m)+\beta_u-\beta_1>0$; its smallest increment is
$\lambda-3=h$. Both original components and all heads have only
three-power denominators. This sharpens the denominator price.

It does not bound the full odd gcd of the cleared pair. The exact paid
gain still has a $+\log_2 G_{n,m}$ term. Therefore the negative quadratic
product budget is not an unconditional upper bound on primitive gain, much
less a barrier to every kernel or polynomial. The slope-six Hankel proof
is an explicit replacement outside that product family.

A product times a small correction polynomial can cancel an additional
aggregate row, but the correction has a new rational denominator. Exact
slope-six tests at $(n,m)=(4,12),(8,24),(16,48)$ give fully paid gains
approximately $-29.79,-315.96,-1728.25$ after one additional cancellation.
These tests reject that cheap-correction expectation; they do not bound all
corrected constructions.

## The bounded defect and the exact missing recurrence

For the depth defect $t_i=\operatorname{popcount}(i)\bmod2$, set
$r=2/3$ and $E_i=\sum_{j=1}^i t_j$. The complete block moments are
the unperturbed moments multiplied by $r^{E_i}$, with

$$
E_{2l+1}=l+1,\qquad E_{2l}=l+t_l.
$$

Thus the odd subsequence is a pure two-component Gaussian with base $q^4$,
points $q^3z_u^2r$ and coefficients $c_uz_ur$. The even subsequence has
points $qz_u^2r$ and the additional factor $r^{t_l}$. It is not the
same cumulative-defect sequence at half scale.

An even-supported product tuned to the odd subsequence cancels those odd
rows but leaves the first following even row. With truncation $2m+1$ its
first residual has exactly the valuation of $f_{2m+2}$: all nonconstant
terms have a strictly larger valuation. Its leading raw gain is
$-2(\lambda\log_2 3-\kappa)m^2-4\lambda\log_2 3\,n^2$.
Complete primitive tests at $n=1,2,4,8$, $m=4n$, have negative gain.
This does not prohibit other automatic-sequence constructions.

The unchanged polynomial Hankel construction also fails its first tests
on the slope-five defect. At degree four its actual tail determinant
valuation is 463, against 633 for the unperturbed two-component source,
and its fully primitive original gain is approximately $-3.81$.
Degrees six, eight and twelve give further negative gains. The source
and every original coefficient are retained in these comparisons.

The mechanism behind the loss is explicit. With $Q=1/q$, the unperturbed
rescaled tails obey

$$
v_{k+1}=Q^kv_k-g_k,\qquad g_k=c_0z_0^k+c_1z_1^k.
$$

The operator $(1-z_0B)(1-z_1B)$, where $B$ shifts an index backwards,
annihilates $g_k$. After the parity split the remaining forcing is
$(c_0a_0^k+c_1a_1^k)r^{t_k}$. Since $(t_1,t_2,t_3)=(1,1,0)$,
its recurrence residual at index three is
$(1-r)(c_0a_0^3+c_1a_1^3)$, generally nonzero and nonzero for the
specified points. A word-dependent operator must replace this failed
annihilator and pay its coefficients. Bounded defects alone do not retain
either the cubic source valuation or the odd-content dividend.

## Live continuation

The remaining concrete target is the original-source polynomial or affine
supplier for the bounded-defect word, followed by a construction selected on
every H1 word. The [coupled-branch tests](bounded_defect_lift/coupled_failures.md)
retain the exact even/odd identities, shared and free branch coefficients,
unequal allocations and a nonlinear digital replacement. Their negative
finite budgets do not exclude a more effective dyadic or nonlinear operator.
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 instead gives a uniform affine coefficient section without a fixed annihilator]].
That estimate leaves source-specific nonvanishing open: an affordable
congruence direction may be an exact source zero. The
[complete selection sketch](bounded_defect_lift/_index.md) states both this
remaining arithmetic link and the separate arbitrary-H1 extension.

For structured words, backward difference operators also give a direct
route to a cubic three-adic coefficient dividend. This is a separate
continuation beyond the dividend-free L3968 proof; finite extra content
does not itself establish its rate. Neither fixed-pattern success nor local
short-window failure settles the arbitrary-H1 link.
