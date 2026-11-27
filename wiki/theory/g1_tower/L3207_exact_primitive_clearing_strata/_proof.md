---
name: theory/g1_tower/L3207_exact_primitive_clearing_strata/_proof
desc: "Author-recorded proof of the saturated original image determines the full clearing denominator and every attainable dyadic clearing stratum."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# theory/g1_tower/L3207_exact_primitive_clearing_strata/_proof

***

Saturation means that rational coordinates in the coefficient basis are
integral exactly when the resulting coefficient vector is integral.
Cramer's rule therefore gives the least denominator

$$L(z)=\frac{|\det I|}{\gcd(\det I,\det(z,I_2),\det(I_1,z))}.$$

The image of the least lift is $Lz$, whose full gcd is $L$ because $z$
is primitive. The cleared coefficient polynomial is itself primitive:
if all its coefficients had a common divisor $d>1$, its integral image
would show $d\mid L$; dividing the coefficients by $d$ would then
clear the same rational preimage with the smaller denominator $L/d$.
For $I=gJ$ put $N=\operatorname{adj}(J)z$.
Since $JN=(\det J)z$, primitivity gives $\gcd(N_1,N_2)\mid k$.
Cancel $g$ in Cramer's formula to obtain
$L=gk/\gcd(k,N_1,N_2)$. Its full divided coefficient cost is
$D_n(LP_z)/L=h_n(z)$, so larger content alone is no saving.

For the dyadic part, remove the common factor $2^s$ and choose a column
$(a_1,b_1)$ of $I'$ with $a_1$ odd. Over $\mathbb Z_2$, this column
and the determinant show that the image consists exactly of pairs
$(a,b)$ with $a\rho_I+b\equiv0\pmod{2^r}$, where
$\rho_I=-b_1/a_1\pmod{2^r}$. An odd-slope primitive target has minimum
clearing valuation $r-\min(r,v_2(a\rho_I+b))$ in this image. Restoring
$2^s$ adds $s$, proving the formula. If both slopes of $I'$ are even,
one intercept is odd, so the determinant of an odd-slope target with
that column is odd. Cramer's rule then gives $\delta=s+r$.

Write a frontier pair as $(a,2^Hw_2-\rho a)$ with $a$ odd. A mismatch
at $\tau<\min(H,r)$ forces contact valuation $\tau$. Agreement through
$r$ when $H\ge r$ forces capped contact $r$. In the remaining case,
$H<r$ and agreement through $H$, contact ranges from $H$ to $r$ after
capping. Every value is attained, including with the primitive-three guard:
for $0\le j\le r-H$ use

$$z_j=(3,2^{r-j}-3\rho_I).$$

These pairs are primitive, have odd slope, satisfy the frontier and
$3\nmid z_{j,2}$, and have $\delta=s+j$.

The distinction matters even at one actual positive integer. At $M=1587$,
$N=6$, $n=3$, $H=11$, the series prefix is $f=3q^2+12q^3$.
A saturated coefficient basis is $(-1,4,-16,64),(0,1,-4,16)$ and its image
columns are $(365,329),(98,122)$. Their determinant is $12288$;
$s=0,r=12,\rho_I=3635$. The guarded frontier pairs $(3,-2713)$ and
$(3,-665)$ have least lifts $L=3,6$, costs $1749,435$, and actual
valuations $11,12$, respectively. Thus clearing is not constant on this
frontier.

For comparison of gains, let $\nu=v_2(aM+b)$ and $H\ge2n$. The nominal
gain of the least lift and the horizon gain obey the exact identity

$$G_0=\frac{2^{2n-\delta}}{h_n(z)},\quad
G_H=\frac{2^{\min(\nu,H)}}{h_n(z)},\quad
\frac{G_H}{G_0}=2^{\min(\nu,H)+\delta-2n}.$$

For a genuine prefix the least integral lift has valuation at least $2n$,
so the exponent is nonnegative. These two gains must still not be identified.
