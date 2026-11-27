---
name: theory/g0_cycles/L1123_repeated_word_norm_masking/_proof
desc: "A monic polynomial for the divided inverse of beta forces full norm divisibility; a repeated positive rational word realizes it."
tags: []
sources: []
created: 2026-10-25T00:42:30Z
updated: 2026-10-25T00:42:30Z
---

# theory/g0_cycles/L1123_repeated_word_norm_masking/_proof

***

Let $R=\mathbb Z[1/2]$, $G=\Delta/p$ and
$\eta=G/\beta$ in $B\otimes\mathbb Q$. The inverse exists because
$N(\beta)\ne0$. Expanding $(3+\beta)^K=2^A$ gives

$$
\sum_{j=1}^{K}\binom Kj3^{K-j}\beta^j=\Delta.
$$

Substituting $\beta=G/\eta$ shows that $\eta$ satisfies

$$
T^K-\sum_{j=1}^{K}
 \binom Kj3^{K-j}\frac{\Delta^{j-1}}{p^j}T^{K-j}=0.
$$

The $j=1$ coefficient is integral because $p\mid K$. For $j\ge2$,
$v_p(\Delta^{j-1})\ge2(j-1)\ge j$. All coefficients are therefore
integers. The algebra $C=B[\eta]$ is a finite torsion-free $R$-module
of rank $K$, hence free, and contains $B$.

By [[theory/g0_cycles/L1122_additive_cycle_ideal_minimum/_index|L1122's ideal
identity]], every $y\in I$ has $y=\beta b+Gc$ with $b,c\in B$.
Thus $y/\beta=b+\eta c\in C$. Multiplication on $C$ has a dyadic
determinant, so

$$
N(y)=N(\beta)N_C(y/\beta)
$$

has absolute odd part divisible by $\Delta$ whenever it is nonzero.
The element $\beta$ attains $\Delta$, proving $\mu_B=\Delta$.
This uses a finite explicit order, not an unproved assertion about a
maximal order or an ideal class group.

## Exact positive rational example

For $v=(1,2,2)$, $\Delta_v=5$ and $\rho_v=23$. Its orbit is

$$
\frac{23}{5}\xrightarrow{e=1}\frac{37}{5}
\xrightarrow{e=2}\frac{29}{5}
\xrightarrow{e=2}\frac{23}{5}.
$$

For $w=v^5$, the geometric repetition formula gives

$$
K=15,\quad A=25,\quad\Delta=19205525,\quad
\rho=88345415,\quad G=3841105=\Delta/5.
$$

Here $5\mid K$ and $25\mid\Delta$, so the preceding argument
applies. The minimum orbit value exceeds three and the spread is less
than two. The block quotients are $7/5$ and $17/5$; none is an integer.

There is also a direct product-order description. Factor

$$
z^{15}-2^{25}=(z^3-32)\Psi,\qquad
P_w=(z^2+2z+8)\Psi.
$$

On the base factor, $\Psi=5\cdot2^{20}$ and
$5=(z-3)(z^2+3z+9)$. On the other factor $P_w=0$.
Consequently $P_w\in\beta O$ in the two-factor product order,
although $P_w\notin\beta B$. The norm obstruction cannot see this
remaining lattice defect. This example is repeated, so it does not
obstruct primitive-root preprocessing of a hypothetical integer cycle.

## Necessary trace condition for the same mechanism

For a general reduced denominator $q=\Delta/G$, put
$\eta_q=(\Delta/q)/\beta$. Logarithmic differentiation of
$z^K-2^A$ at $z=3$ gives

$$
\operatorname{Tr}(\beta^{-1})=\frac{K3^{K-1}}{\Delta},\qquad
\operatorname{Tr}(\eta_q)=\frac{K3^{K-1}}q.
$$

If $\eta_q$ is integral over $R$, the trace, a rational number integral
over $R$, belongs to $R$. Since $q$ is coprime to six, this forces
$q\mid K$. This is necessary for this mechanism only. Failure of
this test does not construct a small additive norm.
