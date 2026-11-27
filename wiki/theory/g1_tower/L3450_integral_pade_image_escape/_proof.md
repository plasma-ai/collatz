---
name: theory/g1_tower/L3450_integral_pade_image_escape/_proof
desc: Exact Gauss reduction decides the nonzero character minimum; positive rounding keeps the full index and prefix in the bank norm.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3450_integral_pade_image_escape/_proof

***

All coefficients of $\Phi$ are integers. Formal contact at order
$L$ implies $v_2(3^DP(x)-3^DQ(x)\Phi_2(x))\geq L$, since
$x=2/3$ and $3$ is a dyadic unit. The full integral kernel is
mapped by an integer linear map, so every vector of $\Lambda$ has
an integral polynomial preimage. A proved stronger precision on a basis of
$\Lambda$ holds for every integral combination. Precision $e$ below
is an integer lower bound for the dyadic valuation.

Work first in the weighted coordinates $(aA,bB)$. A Gauss-reduced basis
satisfies

$$
 \|v\|\leq\|w\|,\qquad
 2|\langle v,w\rangle|\leq\|v\|^2.
$$

Set $\mu=\langle v,w\rangle/\|v\|^2$ and
$h^2=\|w\|^2-\mu^2\|v\|^2$. For integer $k,l$,

$$
 \|kv+lw\|^2=(k+l\mu)^2\|v\|^2+l^2h^2,
 \qquad h^2\geq\tfrac34\|w\|^2.
$$

For $|l|\geq2$ the norm is strictly greater than $\|w\|$.
For $|l|=1$ the nearest integer choice of $k$ is zero, with
possible ties when $|\mu|=1/2$. For $l=0$ the shortest nonzero
vector is $v$. If $v_A\not\equiv0\pmod3$, it already escapes.
If $v_A\equiv0$ and $w_A\not\equiv0$, an escaping vector has
$l\not\equiv0\pmod3$, so $w$ attains the minimum. If both
coordinates vanish modulo three, every image vector does. Negation sends either
nonzero residue to the prescribed residue one without changing the norm.
This proves the exact class minimum, including the second-basis-vector branch.

For a positive vector let $z_i=|v_i|+|w_i|$ in the weighted coordinates.
Rank two makes each $z_i>0$. Express $z$ in the real basis and
round both coefficients to integers. The resulting $y\in\Lambda$
satisfies $z_i/2\leq y_i\leq3z_i/2$, hence is strictly positive.
With $\lambda=\|v\|$ and $\delta=\lambda h$, Gauss reduction gives

$$
 \lambda^2\leq\frac{2\delta}{\sqrt3},\quad
 \|w\|\leq\frac{2\delta}{\sqrt3\lambda},\quad
 y_1+y_2\leq\frac{3\sqrt2}{2}(\lambda+\|w\|)
 \leq2\sqrt6\,\frac\delta\lambda<5\frac\delta\lambda.
$$

Every rounding uses an integer combination of the retained polynomial lifts.
Their coefficient sizes may be large; no coefficient-height estimate has been
deduced from the small evaluations.

For the exact source from
[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444]], use
$M_s=(3^SM+E)/2^T$, $\Phi_2(x)=-3^dM_s$, $d\geq1$.
Then

$$
 W(M)=2^TA+3^dEB+3^{S+d}BM,\quad
 N_s=2^T|A|+3^d(E+3^S)|B|.
$$

For the one original $M\geq1$, this is an integer divisible by
$2^{e+T}$, and $|W(M)|\leq MN_s$. If $A$ is a unit modulo
three, so is $W(M)$. Alternatively $A,B>0$ gives $W(M)>0$.
Either guard proves the stated bank inequality. The more general sufficient
guard $v_3(A)<d+v_3(B)$ follows by comparing the two summands of
$W$; use $v_3(0)=+\infty$.

With $a=2^T$, $b=3^d(E+3^S)$, the positive construction gives
$N_s<5\delta/\lambda$. If the unweighted index is $2^\nu m$,
then $\delta=ab2^\nu m$, which proves
$M>\lambda2^{e-\nu}/(5bm)$. Neither the odd factor $m$, the
source factor $b$, nor a deficit $\nu-e$ can be dropped.

If the complete gcd of the two coefficients of $W$ is $g$, division
loses $v_2(g)$ precision bits and divides its norm by $g$.
The net improvement is exactly the odd part $g/2^{v_2(g)}$.
Dividing a bank polynomial is distinct from claiming that its polynomial
preimages remain integral after division.

For finite completeness certificates, let $C$ be the original constraint
matrix. If an integral row matrix $K$ annihilates $C$, has the full
rational kernel rank, and is primitive in its ambient integer lattice, its row
lattice is the entire integral kernel: every integral vector in that rational
subspace has an integer multiple in the row lattice, and primitivity removes
that multiplier. The gcd of maximal minors, computed by Hermite form of
$K^{\mathsf T}$, is one exactly when it is primitive. The full projected
image index can then be compared with the proposed two-vector image basis.
This is the finite replay's completeness test.

The exact minimum is a consumer, not a cofinal supply theorem. In particular,
$\Gamma_H=\{(A,B):A+243B\equiv0\pmod{2^H}\}$ has full index
$2^H$, contains $(-243,1)$, and every vector with $A$ a unit
modulo three has $|A|+243|B|\geq2^H$. Equality is attained by
$(2^H,0)$. Thus an index alone cannot force a successful escaping norm.
The actual cyclic controls have rank-one images once contact exceeds the
numerator and denominator cross-degree; the rank-two positive construction
does not apply to them.
