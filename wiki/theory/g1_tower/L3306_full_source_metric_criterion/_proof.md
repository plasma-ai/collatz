---
name: theory/g1_tower/L3306_full_source_metric_criterion/_proof
desc: Exact quotient least squares, binary Gauss reduction and odd integral lifts give the same-bank inequality.
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T21:22:29Z
---

# theory/g1_tower/L3306_full_source_metric_criterion/_proof

## The complete quotient metric

Retain L3305's full source basis and injective graph G. Put Q=GG^t.
This matrix is positive definite. Lagrange multipliers, or completing
the square on xQx^t subject to xI=h, give

$$
 C_2(h)^2=\min_{xI=h}\|xG\|_2^2
 =h[I^tQ^{-1}I]^{-1}h^t.
$$

For N graph coordinates the elementary norm inequalities imply

$$
 C_2(h)\leq C_{\mathbb R}(h)\leq\sqrt N C_2(h).
$$

The right inequality uses the least-squares minimizer as a candidate for
the 1-norm problem; it does not replace the full graph by the evaluated
image. In a chosen odd particular section G0 and a complete rational
kernel graph NG, the least-squares graph is explicitly

$$
 G_* =G_0-G_0(NG)^t[(NG)(NG)^t]^{-1}NG.
$$

Its even denominators need not be legal source coefficients. L3305
approximates its kernel coordinates with odd denominators instead.
For an integral kernel basis put T=sum_j ||(NG)_j||_1. Given
epsilon>0, choose the odd integer q=2 ceil(T/epsilon)+1. Rounding
each kernel coordinate down to a multiple of 1/q gives graph error
at most T/q<epsilon when T>0, and zero error when T=0. The ceiling
is needed because G, and therefore T, may be rational. Together
with the odd particular section this gives only odd denominators;
clearing their least common multiple produces an integral source row.

## The exact second minimum

The lattice M has power-of-two index in Z^2: its Smith conditions are
precisely the dyadic parts of the integral image conditions. Choose its
integer basis H. Exact binary Gauss reduction supplies a unimodular U
with

$$
 U H S H^t U^t=
 \begin{pmatrix}a&c\\c&b\end{pmatrix},
 \qquad a\leq b,\quad 2|c|\leq a.
$$

Let e,f be the corresponding basis of M. The squared norm of me+nf is
a m^2+2cmn+b n^2. For |n|>=2, completing the square bounds it below by
n^2(b-c^2/a)>=3b. For |n|=1, the nearest integer to -cn/a is zero,
possibly with a tie, so the minimum is b. For n=0, nonzero multiples
of e have squared norm at least a. Thus e is shortest and sqrt(b) is
exactly the second successive minimum. In particular e,f realize both
successive minima and are a lattice basis.

Every basis row h of M has gcd 2^a_h for some nonnegative a_h: its gcd
divides the determinant of a basis containing it, and that determinant
is a power of two.

## Same-integer comparison

For h=e and h=f, L3305 gives actual odd source lifts, with independent
primitive images, normalized price at most

$$
 2^{-a_h}(\sqrt{Nb}+\epsilon),
$$

and guaranteed primitive precision V0-a_h. The complete coefficient
norm is assumed to bound the absolute bank value for EVERY integral
source combination: for all s in Z^r,
|W_Y(sI)|<=max(1,Y)||sG||_1. A bound on the chosen basis rows alone
does not imply this hypothesis, since their graphs may cancel.
Apply this hypothesis to each actual integral odd lift. Two independent
affine forms cannot both vanish at the same Y.
For at least one of these primitive forms, its value is a nonzero
ordinary integer, hence

$$
 2^{V_0-a_h}
 \leq |W(Y)|
 \leq\max(1,Y)2^{-a_h}(\sqrt{Nb}+\epsilon).
$$

Cancel 2^(-a_h) and let epsilon decrease to zero. This proves
2^V0<=max(1,Y)sqrt(Nb). Therefore a cofinal sequence with
V0-(1/2)log2(Nb) tending to infinity contradicts one fixed positive
integer Y.

The infimum of the maximum real 1-norm cost over independent pairs in
M lies between sqrt(b) and sqrt(Nb). The criterion thus loses at most
(1/2)log2 N relative to that common-precision optimization. It need
not capture extra valuation available for individual source rows.

The same argument applies to uY-v after changing the constant image
column's sign, and to another multiplier with its own literal graph.
An admissible cyclic bank is not excluded: either its short image has
rank one at the root, or the displayed size inequality holds. A family
of finite integer realizers cannot replace the one fixed Y required
in the contradiction.
