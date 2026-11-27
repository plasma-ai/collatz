---
name: theory/g1_tower/L3451_periodic_reset_image_index/_proof
desc: The full two-dimensional integer kernel gives the exact index, primitive original-bank form, and least coefficient lift at one cut.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3451_periodic_reset_image_index/_proof

***

Fix $r\geq3$, $D=r+1$, $L=2r+2$, and $t=2^{r-1}$.
The source exponents in the first two blocks are $e_j=j+\lfloor j/r\rfloor$.
Every specified gap is one, so the coefficient at $e_j$ is $2^j$.
Consequently, with the actual continuation source $\Phi_{\rm tail}$,

$$
 \Phi(X)=P_r(X)(1+2^rX^{r+1})
              +2^{2r}X^{2r+2}\Phi_{\rm tail}(X),\qquad
 P_r=\sum_{j=0}^{r-1}2^jX^j.                         \tag{1}
$$

The reference series $F_r=P_r/(1-2^rX^{r+1})$ has exactly the same
coefficients below $L$. Thus it defines the same degree-$D$ Padé
kernel. Multiplication by $1-2X$ gives, modulo $X^L$,

$$
 (1-2X)F_r=1-2^rX^r+2^rX^{r+1}-2^{2r}X^{2r+1}.
$$

Let $Q=\sum_{j=0}^{r+1}q_jX^j$. If $[QF_r]_n=0$ for
$r+2\leq n\leq2r+1$, taking consecutive differences of these
equations yields

$$
 q_2=\cdots=q_r=u,\qquad q_{r+1}=u-2^rq_0.
$$

For clarity, the difference equations at $r+3\leq n\leq2r$ are
$-2^rq_{n-r}+2^rq_{n-r-1}=0$, and the last one has the extra term
$-2^{2r}q_0$. The original equation at $n=r+2$ becomes
$2^rq_1+(2^r-2)u=0$. Therefore

$$
 (t-1)u=-tq_1.
$$

Since $\gcd(t,t-1)=1$, every integral solution has $u=tk$,
$q_1=(1-t)k$, and is exactly

$$
 Q=q_0Q_0+kQ_1,\quad
 Q_0=1-2^rX^{r+1},\quad
 Q_1=(1-t)X+t(X^2+\cdots+X^{r+1}).                  \tag{2}
$$

Conversely these expressions satisfy the first equation and every difference,
so (2) is the full integral kernel, not a finite-index sublattice.
The corresponding numerators are $P_0=P_r$ and

$$
 (P_1)_0=0,\quad (P_1)_j=2^{j-1}-t\ (1\leq j\leq r),\quad
 (P_1)_{r+1}=t(2^r-1).
$$

Direct multiplication, or the coefficient equations and the top coefficient,
gives the exact cross-difference

$$
 P_0Q_1-P_1Q_0=2^{2r-1}(2^r-1)X^{2r+2}.           \tag{3}
$$

At $x=2/3$, multiply both evaluations by $3^D$. Equation (3) then
shows that the two image rows have determinant
$2^{4r+1}(2^r-1)$. This is the full image index by (2).
For $F_r$, $Q_0F_r-P_0=0$, while (3) gives the second row's exact
error valuation $4r+1$, since $Q_0(x)$ is a dyadic unit.

The difference between (1) and $F_r$ has dyadic valuation at least
$2r+L=4r+2$: both continuation series have integral coefficients.
Multiplication by either integral $Q_i$, and clearing by the odd integer
$3^D$, cannot lower that bound. Hence the actual continuation still has
exact common precision $4r+1$. No periodic continuation is assumed.

The first cleared image is

$$
 A_0=9(4^r-3^r),\qquad B_0=3^{r+1}-2^{2r+1}.       \tag{4}
$$

For the second row, reduction modulo three keeps only its top numerator
coefficient, multiplied by $2^D$. That coefficient is
$t(2^r-1)$, a unit modulo three exactly for odd $r$.
Since $A_0\equiv0\pmod3$, the raw escaping class is empty exactly
for even $r$.

Initial depth three gives $\Phi_2(x)=-27M$, by
[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444's original-bank identity]].
The complete gcd of the coefficients of $A_0+27B_0M$ is nine. Indeed
$4^r-3^r$ is prime to three and

$$
 B_0\equiv3^r\pmod{4^r-3^r},
$$

so $\gcd(4^r-3^r,B_0)=1$. Division by nine loses no dyadic precision.
It gives

$$
 W_*(M)=(4^r-3^r)+3(3^{r+1}-2^{2r+1})M.             \tag{5}
$$

Its constant is a unit modulo three and its linear coefficient is divisible
by three. Thus it has no integer root. For $r\geq3$, $B_0<0$,
and the full coefficient l1 norm of (5) is $7\cdot4^r-10\cdot3^r$.
An actual compatible positive integer $M$ therefore satisfies

$$
 2^{4r+1}\leq|W_*(M)|
 \leq M(7\cdot4^r-10\cdot3^r),
$$

which proves the bank bound. This remains a valid finite-prefix constraint:
the first $2r$ complete tolls already determine the required congruence.

The endpoint clocks also keep the complete source. Summing the specified
depths and gaps, and using the reset recurrence for the offset, gives

$$
 S=2r+3,\quad T=4r+2,\quad
 E=(4^r-3^r)(3^{r+1}+2^{2r+1}),\qquad
 M_{2r}=\frac{3^SM+E}{2^T}.                         \tag{6}
$$

One way to check the offset without a recurrence expansion is to evaluate the
finite part of (1). Its exact source identity is
$\sum_{j<2r}2^jx^{e_j}=3^3E/3^S$. The finite part evaluates to
$(4^r-3^r)(3^{r+1}+2^{2r+1})/3^{2r}$, giving (6).

The evaluation map on (2) is injective by its nonzero determinant. Thus the
specific pair (4) has exactly one integral degree-$D$, order-$L$
preimage, namely $(P_r,Q_0)$. Its least possible maximum absolute
coefficient is exactly $H_{\rm lift}=2^r$. The division in (5) is a
division of the integer bank polynomial; it does not assert that
$P_r/9,Q_0/9$ are integral.

The full coefficient estimate is
$|A_0|+27|B_0|<28\,3^{D+1}H_{\rm lift}$. Its precision-to-cost
ratio exceeds $(8/3)^r/126$. Even charging the image's odd index
$m=2^r-1$ separately once more gives

$$
 \frac{2^{4r+1}}{28\,3^{r+2}2^r(2^r-1)}
 >\frac1{126}\left(\frac43\right)^r\longrightarrow\infty. \tag{7}
$$

The extra factor is unnecessary for this explicit lift, but (7) records that
both costs can be paid at the same cut. For every prime $p\ne2,3$,
taking $r=p-1$ makes $p\mid2^r-1$, so the possible odd prime
factors are unbounded. This follows from the elementary permutation proof of
Fermat's congruence on the nonzero residues modulo $p$.

These are different finite-prefix tests as $r$ varies. H1 does not force
their occurrence, their locations, or a favorable additional original prefix.
The calculation therefore supplies neither a cofinal arbitrary-H1 family nor
a divergent positive integer orbit.
