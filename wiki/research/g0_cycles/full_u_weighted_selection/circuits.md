---
name: research/g0_cycles/full_u_weighted_selection/circuits
desc: "The exact physical lattice in a block conjugacy, local ordinary realizers and the limited force of cyclic circuit equations."
tags: []
sources: []
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:45:00Z
---

# research/g0_cycles/full_u_weighted_selection/circuits

***

The literal alphabet in the [source sketch](_index.md) has S maps
$A=(pS+q)/r$ and $B=(PS+Q)/R$, where

$$
\begin{gathered}
p=3^{27},\quad r=2^{43},\quad q=265188496472939,\\
P=3p,\quad R=2r,\quad Q=660012150190657,\\
G=2^{17}3^{31},\quad \kappa=26852353,\\
h=P-R=5284606410545,\quad c=r-p=1170495537221.
\end{gathered}
$$

These are author-recorded identities and scoped obstructions. The
[exact evidence](evidence/circuit_controls/_index.md) checks the constants,
local realizers and rational circuit controls.
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|An admitted half target settles least-source descent for this whole alphabet]],
but does not exclude every ordinary alphabet source without leastness.
The latter stronger question must keep the admission conditions below.

## Conjugacy and its physical lattice

The identity $cQ+hq=G\kappa$ gives

$$
V=\frac{hS+Q}{G},\qquad
A_V(V)=\frac{pV+\kappa}{r},\qquad
B_V(V)=\frac{PV}{R}.                                  \tag{1}
$$

For a cyclic block order let $D=2^a-3^t$ and let $\Sigma_A$ be the
sum of the prefix-denominator times suffix-numerator monomials at the
A positions. Closure reads $DV_0=\kappa\Sigma_A$.
If S is ordinary, $Y=hS+Q$ is integer and
$DY=G\kappa\Sigma_A$. Since D is prime to G, V is integer at every
boundary. The converse must retain

$$
V\equiv4920850152163\pmod h.                           \tag{2}
$$

This is exactly $h\mid GV-Q$, and both maps preserve it whenever
their input and output are integers. For example
$c(4920850152163)\equiv\kappa\pmod h$, and h, p and r are pairwise
coprime where needed for forward or backward division.

On (2), $S=(GV-Q)/h\equiv-17\pmod{2^{17}}$.
The physical boundary pair $(S+15)/2,(S-15)/32$ is therefore odd and
integral, with the two entries interchanged on the reflected sheet.
For $V\ge1$ it is positive because $G>79h+Q$.
The literal signed U path supplies both full physical tracks. Integer
endpoints force all intermediate phases to be integral: a dyadic
denominator introduced during transport cannot disappear under subsequent
multiplication by three and addition of one. Positive exponents then
force the intermediate phases to be odd. Positivity propagates forward.
Thus positive integer V cycles on (2) reconstruct ordinary physical
sources, with the odd-J seam and physical primitivity conditions retained.

Bare V integrality is insufficient as a proved equivalence here.
Writing the closed S value as $\mathrm{Num}/D$ gives

$$
h\,\mathrm{Num}=G\kappa\Sigma_A-QD.
$$

The condition $D\mid\kappa\Sigma_A$ pays V integrality. It still leaves
$h\mid G(\kappa\Sigma_A/D)-Q$. If $\gcd(D,h)=1$, the latter is
automatic; without that extra condition no proof or integer-cycle
counterexample to the stronger assertion is supplied.
The proved one-way implication ordinary S implies integer V remains useful.
Also $\kappa/\gcd(D,\kappa)$ divides every ordinary V boundary.
No density or independence assertion about these factors is used.

## Circuit equations and their remaining integer input

Index valleys i cyclically, with $\beta_i$ the following maximal B-run
and $\alpha_i$ the preceding maximal A-run. For an ordinary circuit,

$$
V_i=2^{44\beta_i}y_i,\qquad
cV_i-\kappa=3^{27\alpha_i}\nu_i,
$$

where $y_i,\nu_i$ are positive integers, y is odd, and nu is prime to
three. The next A step forces the peak, hence y, odd. The preceding
B-run makes the peak divisible by three; since $\kappa$ is prime to
three, the A-run residual nu is a three-adic unit.
The A fixed point $\kappa/c<1$ makes these residuals positive.
Eliminating y gives

$$
3^{28\beta_i}(3^{27\alpha_i}\nu_i+\kappa)
=2^{44\beta_i}(2^{43\alpha_{i+1}}\nu_{i+1}+\kappa).     \tag{3}
$$

One must also impose
$c2^{44\beta_i}\mid3^{27\alpha_i}\nu_i+\kappa$ and (2).
Rational solutions of (3) do not pay these ordinary conditions. The
evidence checks the two-circuit closed formula for run quadruples
$(2,1,3,1),(3,1,4,2),(7,3,10,4)$; each is a positive rational
control without ordinary V.

With $\phi(V)=-\log(1-\kappa/(cV))$, the exact valley-peak identity is

$$
(a-t\log_2 3)\log2
=\sum_{\text{valleys}}\phi(V_i)
-\sum_{\text{peaks}}\phi(V'_i).                        \tag{4}
$$

It follows by telescoping $cV-\kappa$ along each A-run and the exact
multiplication along each B-run. This is the same run identity as (3),
not a second independent conductor. Its weighted sum can concentrate on
a few small valleys while other valleys are arbitrarily high.

More generally, the cyclic integer matrix with rows
$r_iV_{i+1}-p_iV_i=\kappa\,1_{i\text{ is A}}$ has determinant
$\pm D$ and Smith form $\operatorname{diag}(1,\ldots,1,D)$.
For $J\ge2$, two $(J-1)$-minors are the products of the first $J-1$
values of r and of p, respectively, pure powers of two and three.
Their gcd is one, so the penultimate determinantal divisor is one.
The $J=1$ assertion is immediate. Thus linear elimination of the entire
cyclic system returns the same D obstruction, alongside the separate
physical slice (2). Size or order information could still add a
restriction; this calculation rules out neither.

## A conditional two-circuit exclusion

Put $\rho=28\log_2(3)/44<101/100$ and $L_i=\log_2 V_i$.
The ordinary run inequalities give
$\beta_i\le L_i/44$, peak value at most $V_i^\rho$, and
$\alpha_{i+1}<(41+\rho L_i)/43$ because $c<2^{41}$.
The following A-run decreases the peak. Rooting at the least valley,

$$
t<\frac{13}{10}\sum_{i<k}L_i+26k
\le\frac{13}{10}k(101/100)^kL_0+26k.                  \tag{5}
$$

At a boundary in the block containing the physical minimum u,
$S_b\le64u+15$. The constant $G>79h+Q$ yields $V_{\min}\le V_b<u$.
Consume exactly the conditional ordinary minimum premise

$$
u<\frac{2^{18433}}3(2t)^{17/3}
$$

identified in
[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_proof|L11055's minimum-premise account]].
It gives $L_0<18440+6\log_2 t$. For $k\le2$, (5) implies
$t<3(18440+6\log_2 t)+52$, impossible for $t\ge2^{355}$:
it fails there and the difference is increasing afterward.
[[theory/g0_cycles/L11061_block_context_threshold/_index|The exact finite threshold excludes every smaller possible period]],
so there are no one- or two-circuit ordinary sources **conditional on
that retained minimum premise**. The evidence checks constants, not
the premise. Unbounded k remains permitted by (5).

## Fixed local ordinary windows do exist

For a prescribed future block word write the V map as $(aV+b)/d$, with
a a power of three and d a power of two. All intermediate values are
integral exactly when $V\equiv-b/a\pmod d$.
For a past word ending at the root, backward integrality is
$V\equiv b/d\pmod a$. Endpoint integrality forces every intermediate
one because the other prime is a unit during each division.
The Chinese remainder theorem combines the two classes with (2):
there is exactly one class modulo

$$
h\,2^F3^B,                                           \tag{6}
$$

where F is the future exponent total and B the past odd-step count.
Its sufficiently large positive representatives give ordinary S and
positive odd physical phases throughout the window. If the asymptotic
slopes impose a strict local minimum at the root, that order persists
for sufficiently large representatives.

For the explicit window AAA followed by BBA, rooted before the first B,
$F=131$ and $B=81$. Backward A expands above its fixed point and the
forward slopes of B, BB and BBA exceed one. The exact class and three
positive representatives are retained and checked. These are genuine
ordinary finite windows, not ordinary cyclic sources.

This blocks exclusion by fixed local integrality and shape conditions
alone, even with the physical slice restored. It does not cover windows
growing with period, all-root global selectors, noncontiguous forms or
cyclic closure. The [large-minimum controls](discriminating_controls.md)
likewise show that real run-size restrictions alone leave the ordinary
residuals unpaid. Complete ordinary admission remains the additional input.

The corrected V cycles on (2), with the physical conditions, would be
nonfixed positive Collatz cycles. The classical cycle conjecture excludes
them. No converse from this restricted exclusion to the full cycle
conjecture, or new implication to a recognized S-unit or unbounded
few-minima problem, is established. The published rational-cycle context is
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's introduction and Theorem 2.1]];
it supplies no missing ordinary admission.
