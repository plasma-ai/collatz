---
name: theory/g0_cycles/L2074_odd_return_signed_correction/_proof
desc: "Proof of L2074: An odd-reversal segment has an exact nonnegative signed-coefficient correction in its smaller ordinary-value return."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2074_odd_return_signed_correction/_proof

***

The reconstruction in
[[theory/g0_cycles/L2073_joint_word_denominator/_index|L2073 supplies the ordinary coordinate]]

$$Y=\frac{(B+1)\bar x-(B-1)v}{2B}.$$

Write the two affine compositions as in the statement. Every summand
contributing to $\theta_+$ has positive sign; the same summand in
$\theta_s$ has sign $+1$ or $-1$. Thus
$C_-=(\theta_+-\theta_s)/2$ is exactly the sum of the terms with
negative signed coefficient and is nonnegative.
Substituting the two affine formulas in the displayed expression for
$Y'$ and using $v'=-\mu v+\theta_s$ gives

$$Y'=\mu Y+\mu v+\frac{v'}B+\frac{B+1}B C_-.$$

Setting $Y'=Y$, $v'=v$ gives the closed-return formula. Multiplying it
by $cB2^a$ gives the integer equation in the statement.

If only the final letter reverses, each affine term in the signed
composition is positive, so $C_-=0$. With other reversals or with normal
letters after the last reversal, $C_-$ need not vanish. The formula
does not give a bound for that term under ordinary integrality.

For a precise obstruction, take $H=3$ and

$$f=(2,1^8,4,4,1^5,4),\qquad R=\{9,10,16\},$$

with zero-based indices. Its denominators are
$q=1015513$, $d=263357891$. At its unique small crossing phase $i=5$,

$$v=\frac{13548707}{263357891},\qquad
Y=\frac{45457949359596661}{267443361963083},$$
$$\mu=\frac{129140163}{134217728}>\frac12,\qquad
C_-=\frac{2970619}{524288}>0.$$

These values satisfy the corrected identity exactly. Omitting the
correction or extending an automatic gain bound $\mu<1/2$ to this return
is false. At its minimum ordinary phase $i=11$ one instead has

$$Y=\frac{8133958720422709}{267443361963083}>30,\qquad
v=-\frac{21828349}{263357891}.$$

All three reversal outputs lie outside $0<v<1/3$. Thus the minimum
need not be a small positive reversal output on the rational relaxation.
Clearing $qd$ produces one primitive 34-phase positive odd integer
cycle with forcing $qd$ and literal exponents. The example does not pass
the two unit-source divisibilities and does not refute unit-source descent.
