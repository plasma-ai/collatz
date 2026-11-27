---
name: theory/g1_tower/L3670_proportional_gap_source_local_divisors/_proof
desc: The moving source connection has explicit localized diagonal factors and all-order
  elementary exponents at two, three and five. Proof and scope.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# theory/g1_tower/L3670_proportional_gap_source_local_divisors/_proof

***

## Localized diagonal form

Use the notation of L3669. Over $\mathbb Z[1/(2a(a+2)),t]$, every
$J_m$ is invertible because its determinant is a monomial unit.
In $J_h$, divide rows $1,2$ by $q,q'$, subtract row $1$ from row $0$
and $q$ times row $1$ from row $2$, and pivot on the unit last entry
of row $1$. The remaining block is $(R-1)K$, with

$$K=\begin{pmatrix}(R+1)p&-s\\-sp&s^2-(R+1)p\end{pmatrix},\qquad
\det K=-p(Ru_0-u_1)(Ru_1-u_0). \tag{1}$$

The entry $-s=-u_0(a+2)/a$ is a unit in this ring. A second unit pivot,
absorbing monomial unit factors, proves

$$T_h\sim\operatorname{diag}(1,R-1,(R-1)(R-a/2)(R-2/a)). \tag{2}$$

These are explicit invertible elementary operations; no assumption
that the ring is a principal ideal domain is used. At $a=3$, this
covers all local primes other than $2,3,5$.

## Finite symbolic certificate at two and three

Set $a=3$ and $x=r^{-h}$. Substitution in L3669's matrices makes
$T_h$ a fixed $3$-by-$3$ Laurent-polynomial matrix over $\mathbb Q(t)$.
Its minors of sizes $1,2,3$ contain respectively $78,89,5$ nonzero
Laurent terms in total. The exact expansion and every term comparison
are reconstructed by
[connection_symbolic.py](../../../research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/util/connection_symbolic.py).
The minimum orders, for every integer $h\ge1$, are

| minor size | minimum $t$-order | minimum $3$-order |
|---:|---:|---:|
| 1 | $-468h-1116$ | $-6h-44$ |
| 2 | $-468h-514$ | $-4h-53$ |
| 3 | $-208h+1062$ | $4h-43$ |

Here $v_t=20v_2$, and for $c=\sum_{e=0}^{19}c_et^e$,
$v_t(c)=\min_e(20v_2(c_e)+e)$. Distinct basis indices have distinct
residues modulo twenty, so there is no cancellation in this formula.
The coefficientwise three-order is $\min_e v_3(c_e)$; an attaining
coefficient is also checked to be a unit after normalization.

The following nested minors attain the displayed minima by one term
of strictly least order. Indices are zero-based.

| place | rows; columns | $x$ exponent | coefficient |
|:---|:---|---:|:---|
| $t$, size 1 | $(2);(0)$ | 18 | $3^{42}t^4/2^{56}$ |
| $t$, size 2 | $(1,2);(0,1)$ | 18 | $19\cdot3^{18}t^6/2^{26}$ |
| $t$, size 3 | all; all | 8 | $2^{53}t^2/3^{39}$ |
| $3$, size 1 | $(0);(2)$ | -6 | $5\cdot2^{57}t^{17}/3^{44}$ |
| $3$, size 2 | $(0,1);(1,2)$ | -4 | $2^{71}t^6/3^{53}$ |
| $3$, size 3 | all; all | 4 | $2^{58}t^6/3^{43}$ |

For a term $cx^k$, the orders are $v_t(c)-26kh$ and $v_3(c)+kh$.
The certificate expands all minors, compares their affine orders with
the table, and checks that every required weak inequality, and every
strict inequality inside the attaining minor, holds already at $h=1$
and has nonnegative slope thereafter. The normalized leading
three-adic coefficients are monomial units; their multiplication
determinants modulo three are nonzero. This establishes all-order
noncancellation, rather than extrapolating a finite list of orders.

The attaining minors are nested. Successive normalized unit pivots
give the elementary exponents by differences of their determinantal
orders:

$$(-468h-1116,\ 602,\ 260h+1576)\quad\text{at }t,$$
$$(-6h-44,\ 2h-9,\ 8h+10)\quad\text{in powers of }3. \tag{3}$$

At two, $\mathbb Z_2[t]$ is a discrete valuation ring by Eisenstein.
At three, $\mathbb Z_3[t]$ is finite etale and the unit pivots work
simultaneously in all factors; coefficientwise least order alone
would not justify this conclusion without the unit check.

In the rational $60$-coordinate representation, $\kappa=20q+s$,
$0\le s<20$, contributes $20-s$ two-exponents $q$ and $s$ exponents
$q+1$. Each three-exponent in (3) repeats twenty times. Applying this
to the inverse gives the exact operator-denominator parts
$2^{13h+79}$ and $3^{8h+10}$. Individual inputs can cancel these
powers; this is not a denominator lower bound for every input.

## Exceptional prime five

Put $\pi_5=t^4-2$. Its polynomial is

$$\pi_5^5+10\pi_5^4+40\pi_5^3+80\pi_5^2+80\pi_5+30,$$

Eisenstein at five. Over its degree-five totally ramified field,
$t$ adjoins an unramified extension of degree four: $X^4-2$ is
irreducible modulo five and its derivative is a unit. Thus
$\mathbb Z_5[t]$ is a discrete valuation ring with $w(\pi_5)=1$,
$w(5)=5$ and residue degree four.
Define

$$\sigma=w(R-1),\quad\tau=w(R+1),\quad
\omega=w(R-3/2)+w(R-2/3).$$

The first unit pivot in (1) still applies. Since $p,u_s$ are units
and $w(s)=5$, the least entry order in $K$ is $\min(\tau,5)$;
its determinant has order $\omega$. Therefore the three exponents are

$$0,\quad\sigma+\min(\tau,5),\quad
\sigma+\omega-\min(\tau,5). \tag{4}$$

For exact evaluation expand each $t^{j+4l}=t^j(\pi_5+2)^l$,
$0\le j<4$, $0\le l<5$. If the resulting coefficients are $d_{j,k}$,
then $w=\min_k(5\min_jv_5(d_{j,k})+k)$. Distinct $k$ have distinct
residues modulo five; the unramified basis handles cancellation
within a fixed $k$. An exponent $5q+s$ contributes $4(5-s)$ rational
five-exponents $q$ and $4s$ exponents $q+1$.

The integer Smith replay checks all these formulas at $h=2,3,4,6,19$.
At $h=3$ and $19$, $(\sigma,\tau)$ is $(0,1)$ and $(0,5)$,
with exponents $(0,1,1)$ and $(0,5,10)$. Direct field-minor checks
at $h=7,99$ give $(1,0;0,1,1)$ and $(0,10;0,5,5)$.
The localized diagonal form also passes the $a=5,h=2$ control.
These samples supplement the general algebra and symbolic proof.

## Ordinary-size limitation

The same Laurent matrix has maximum degrees $18,18,8$ among its
entries, two-minors and determinant. Their leading coefficients are
nonzero in every archimedean embedding. Since
$|x|=2^{\beta h}$, $\beta=\log_2 3-13/10$, exterior-power norms
give singular-value logarithms
$18\beta h+O(1),O(1),-10\beta h+O(1)$.
Multiplying worst-case condition bounds along the connections costs
$14\beta h^2+O(h)$ bits. This bound is too large for L3668's deficit
hypothesis; it is not a lower bound on the best basis after saturation.
Local elementary divisors alone do not control that ordinary shape.
