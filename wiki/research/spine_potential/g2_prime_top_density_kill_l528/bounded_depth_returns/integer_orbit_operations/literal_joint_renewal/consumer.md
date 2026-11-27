---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/consumer
desc: "A qualitative coupled product consumer permits sublinear polynomial cost; an effective two-logarithm alternative remains available."
tags: []
sources: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T07:47:36Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/consumer

The qualitative consumer used by the renewal sketch is
[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331's coupled product specialization of published S-unit finiteness]].
For primitive nonzero independent local rows set
$M=P_1P_2\operatorname{nonS}(Z_1)\operatorname{nonS}(Z_2)$, where
$\operatorname{nonS}$ removes powers of 2 and 3. Its elementary proof
couples the three-term tuple height and full common content before applying
Evertse (1984), Corollary 1. For every fixed $\theta<1$ only bounded
positive states admit $M\leq X^\theta$. On one fixed ordinary source,
$M\leq n^2R$, so a cofinal $R\leq C(n)X^{1-\delta}$ with fixed
$\delta>0$ is already sufficient. The conclusion is qualitative and
ineffective, and supplies no pair. Necessary opposite valuation roles do
not give the converse.

## Effective two-logarithm alternative

This is an author-recorded specialization of the published
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud-Laurent Theorem 3, which supplies the p-adic two-logarithm estimate]].
The theorem is imported as published; its proof is not reconstructed here.
It is used by the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/_index|joint renewal sketch]] only after two independent rows at one cut have been supplied.

Write $2^tX=3^sn+C$ for one positive ordinary original and let $(a,b)$
be a primitive local row, $a>0$, $Z=aX+b\ne0$. Put

$$\lambda=3^s/2^t,\quad \beta=v_2(Z),\quad\alpha=v_3(Z),\quad
S=2^\beta3^{\min(s,\alpha)},\quad k=|Z|/S.$$

The complete primitive pullback of $(a3^s,aC+b2^t)$ has quality

$$Q=\frac{S}{a\lambda+|Z-an\lambda|},\qquad
Qk=\frac{|Z|}{a\lambda+|Z-an\lambda|}\leq n. \tag{1}$$

To verify the normalization, the odd part of the pullback gcd is precisely
$3^{\min(s,\alpha)}$; no other odd prime can divide both coefficients
because $(a,b)$ is primitive. The binary content cancels from the ratio
defining $Q$. The source integrality inequality is equivalently the one in
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328's ordinary-source quality bound]].
The integer $k$ is positive and odd. If $P=\max(a,|b|)\leq B<X$, then

$$\frac{X-B}{X+B}\leq Qk\leq n. \tag{2}$$

Indeed $X=n\lambda+C/2^t$ and $n\geq1$ imply
$a\lambda+|Z-an\lambda|\leq aX+|b|$, while
$|Z|\geq aX-|b|$.

Suppose two different primitive local rows $(a,b),(c,d)$ have prices at
most $B$ and qualities at least $\epsilon>0$. Put
$M=\lfloor n/\epsilon\rfloor$. Equation (1) bounds the parts prime to
6 of $U=c(aX+b)$ and $V=a(cX+d)$ by $BM$. They satisfy

$$U-V=cb-ad=\Delta\ne0,\qquad |\Delta|\leq2B^2.$$

Remove the common minimum binary and ternary parts, whose product divides
$\Delta$. If both minima occur in the same term, $X\leq2B^3M+B$.
Otherwise the residual equation, after exchanging sides if necessary, is

$$A2^E-B_03^F=K,\qquad
1\leq|A|,|B_0|\leq BM,\quad0<|K|\leq2B^2. \tag{3}$$

The cases with one zero exponent are elementary. For positive exponents
use the uniform specialization

$$v_2(U_03^F+V_0)\leq
C\bigl(1+\log\max(2,|U_0|,|V_0|)\bigr)(1+\log(F+2))^2. \tag{4}$$

Unequal binary orders of the two coefficients are immediate after removing
their common power of 2. For odd coefficients in the multiplicatively
independent case, Theorem 3 applies with
$\alpha_1=9$, $\alpha_2=(V_0/U_0)^2$, exponents $F,1$, prime 2
and field parameters $D=g=1$. The height of $\alpha_2$ is at most
twice the logarithm of the coefficient bound. Both factors of
$9^F-(V_0/U_0)^2$ are 2-integral, so the valuation of either nonzero
factor is bounded by that of the product.

Multiplicative dependence gives $V_0/U_0=\pm3^j$ with integer $j$.
Factoring this rational power and using the elementary binary lifting
formula proves (4). Here $|j|$ is bounded by the coefficient height.
If the other factor vanishes, the factor of interest, when nonzero, has
valuation one before restoring the common coefficient power of 2.

Let $H=1+\log\max(2,BM,2B^2)$. Equation (4) gives
$E\leq CH(1+\log(F+2))^2$, while the real size of (3) gives
$F\leq C(E+H)$. The resulting self-bound yields
$E,F\leq C'H(1+\log H)^2$: after dividing by $H$, the remaining
unknown grows faster than its squared logarithm. Restoring the removed
common factor proves

$$\log(X+1)\leq C''L(1+\log L)^2,\qquad
L=1+\log(B+1)+\log(M+1). \tag{5}$$

If $X\leq B$, the same conclusion is immediate with a larger absolute
constant. The constants are uniform; no numerical optimization is claimed.

By L11328, a joint product $R$ permits $B\leq n^2R$ and
$\epsilon\geq1/(nR)$, hence $M\leq n^2R$. Thus (5) gives, after
adjusting the absolute constant,

$$\log(X+1)\leq C L_R(1+\log L_R)^2,\qquad
L_R=1+\log(1+n^2R).$$

This statement explicitly pays a varying quality bound. It supplies no
bounded-core or renewal theorem. The native-five derivation replaces
9 by 25, so this consumer alone does not distinguish the three map.
