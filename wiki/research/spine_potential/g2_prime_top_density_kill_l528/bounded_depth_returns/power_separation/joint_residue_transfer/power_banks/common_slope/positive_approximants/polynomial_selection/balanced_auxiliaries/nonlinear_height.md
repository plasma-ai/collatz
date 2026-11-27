---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/nonlinear_height
title: "Nonlinear specialization and source-dependent cancellation"
desc: "Irreducible specialized rows survive, but exact elimination and paid zero curves leave a height problem in the original evaluation quotient."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:30:00Z
---

# Nonlinear specialization and source-dependent cancellation

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

The nonlinear bank must be evaluated before any size or nonzero claim. For
$P=\sum_{j=0}^K P_j(X)Y^j$, $\deg_XP\le d$, retain

$$
p_j=a^dP_j(b/a),\qquad Q(Y)=\sum_jp_jY^j,\qquad
J(y)=\sum_jp_jM^{K-j}(-ay)^j.
$$

All $p_j$ and the full original $y$ matter. If the primitive specialization
of $Q$ is irreducible over $\mathbb Q$ of degree at least two, $J(y_0)\ne0$
for every ordinary $y_0$, since $-ay_0/M$ is rational. The content remains
in $J$. Formal irreducibility of $P$ alone has no such consequence.

## Finite banks after specialization

For each unchanged Thue-Morse and LCG source, all returned saturated-basis
rows in the following one-tail banks have irreducible specializations:

| $(m,d,K)$ | number of rows per source |
| --- | ---: |
| (32,10,2) | 1 |
| (48,16,2) | 3 |
| (64,21,2) | 2 |
| (32,8,3) | 4 |
| (48,12,3) | 4 |

The Thue-Morse two-cut bank 0/48, $m=32,d=10,K=2$, has the same one row.
For cuts 0/24/48, orders 8/12/16, $d=12,K=2$, ten of 23 Thue-Morse rows
and all four LCG rows have irreducible specializations. The retained LCG
four-cut degree-19 cubic bank has the common factors described in
[degree filtration](degree_filtration.md). Thus that factorization is not
universal for nonlinear modules.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|replay]] retains all coefficients, factors, contents,
actual cut residues and original exponents. For $J(y)=\sum_{j=0}^L c_jy^j$
of degree $L\ge1$, set

$$
D=\left\lfloor\frac{2\sum_{j<L}|c_j|}{|c_L|}\right\rfloor+2.
$$

For $y\ge D$, $|J(y)|\ge|c_L|y^L/2$. Every unchanged power source
$y_0>3^N$ exceeds this threshold and twice each relevant modulus; its
positive later cuts are larger. Hence the actual fully canceled values
of these tested rows exceed their forced moduli. This is not merely a
failure of a triangle-inequality upper price. It is also not an assertion
about every integer combination or about unbounded orders.

## Eliminate evaluated powers and pay all divisions

An exact saturated kernel in the row weights cancels the evaluated
$Y^2,\ldots,Y^K$ coordinates. It keeps the entire original polynomial;
no formal degree reduction is inferred. With resulting coordinates
$(p_0,p_1,0,\ldots,0)$, define

$$
J_0=M^Kp_0,\quad J_1=-aM^{K-1}p_1,\quad C=\gcd(J_0,J_1),
$$

and, for $C\ne0$,

$$
L(y)=(J_0+J_1y)/C,\qquad B_{\rm red}=b^m/\gcd(b^m,C).
$$

Then $L\in\mathbb Z[y]$ and $B_{\rm red}\mid L(y_0)$. Every removed
2-primary factor costs precision; the odd part is recorded too. In
particular $M^{K-1}$ is not silently dropped. A zero specialization is
not an escaping witness.

| bank | $(m,d,K)$ | sufficient divided source-cap bits | full coefficient l1-norm bits |
| --- | --- | --- | --- |
| Thue-Morse | (48,16,2) | 125,125 | 82,83 |
| Thue-Morse | (32,8,3) | 76,74 | 82,84 |
| Thue-Morse | (48,12,3) | 119,119 | 122,124 |
| LCG seed 1 | (48,16,2) | 122,122 | 89,94 |
| LCG seed 1 | (32,8,3) | 77,75 | 84,85 |
| LCG seed 1 | (48,12,3) | 116,110 | 132,132 |

These finite sufficient caps are not optimal. The Thue-Morse quadratic
caps improve from 93 bits before elimination, while remaining far below
the unchanged original. The tested T1 elimination basis gives nonzero,
unpaid values; no native control is excluded.

## Pay source-dependent weights

There is an exact finite-bank bound independent of the chosen reduction.
Fix integer polynomials $J_i(y)$ and $H=\max_i\|J_i\|_1>0$. For integer
weights $w$, if $J_w=\sum_iw_iJ_i$ is nonconstant, $y\ge1$ and
$|J_w(y)|\le T$ with $T\ge0$, then

$$
\|w\|_1\ge (y-T)/H.
$$

Indeed the leading coefficient is a nonzero integer and all lower
coefficients have total absolute value at most $\|w\|_1H$. If the
degree is $L\ge1$,
$y^L\le T+\|w\|_1Hy^{L-1}$; divide by $y^{L-1}$ and use $T/y^{L-1}\le T$.
If $J_w$ is constant, the original congruence makes it zero or at least
$b^m$ in absolute value.

For the held sources put $T=b^m$ and
$H_{\rm bits}=\operatorname{bitlength}(\max(H,b^m))$.
Since $y_0>3^N$ and $N>H_{\rm bits}+1$, cancellation of a nonconstant
polynomial down to this scale requires
$\|w\|_1>2^{N-1-H_{\rm bits}}$. The evidence keeps the exact exponent
and original $N$. It also tests actual-source weights
$(J_2(y_0),-J_1(y_0))$ on the finite ordinary GE_bin source, verifying
both the exact zero value of a nonzero polynomial and the weight bound.
This is a finite-bank obstruction: $H$ and $b^m$ grow with order, so it
does not settle the unbounded-order supplier for a fixed source.

## A fully paid irreducible source-zero curve

[[theory/g2_divergence/L4798_irreducible_paid_zero/_index|L4798]] gives an
explicit complete-digit source $y_0=1$ and a polynomial $P=A+BY+CY^2$
of $X$-degree 16 and contact order 48. It is irreducible over
$\mathbb Q[X,Y]$, but

$$
3^{16}P(2/3,Y)=(Y+3)(15605120Y-29131819),\qquad P(2/3,-3)=0.
$$

Both the evaluated absolute price 280892160 and the full coefficient
price 1110131887869 are below $2^{48}$. Thus formal irreducibility plus
a short coefficient vector still does not certify escape. Its exact
integer point-ideal decomposition is

$$
P=(Y+3)\{CY+(B-3C)\}+(3X-2)\frac{A-3B+9C}{3X-2}.
$$

The second coordinate is an integer polynomial, with no discarded index;
the two coordinate norms are 8213 and 9069. Removing $Y+3$ after
specialization leaves the odd value $-75947179$, so loses all $2^{48}$
divisibility. This differs from paying the positive nonzero LCG common factor.

A second retained irreducible quadratic has evaluated price 2921991858,
full coefficient price 1424760371658 and point-ideal coordinate norms
11060,14846, again below $2^{48}$ and with zero source value. Both complete
coefficient lists are retained as evidence inputs and checked independently
of the search. For the returned paid T1 rows the specialized gcd is exactly
$Y+3$ in banks $(48,16,2),(32,8,3),(48,12,3)$, with two, three and three
paid rows respectively. These are finite observations consistent with the
integer consumer, not universal claims about every nonlinear module.

## Exact open input

The surviving construction must bound a nonzero image in the quotient by
the **actual rational-point evaluation kernel**, with all coefficient and
division costs retained. Formal factor stripping does not achieve this.
Specialized irreducibility certifies nonzero values, and finite elimination
improves some prices, but neither supplies an unbounded original-source
height estimate. This input is unknown, not refuted. The explicit paid
irreducible curve and its point-ideal decomposition are the first test
that any proposed quotient estimate must survive.
